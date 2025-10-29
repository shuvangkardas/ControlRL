
import os
import ctypes
import numpy as np
import logging
from datetime import datetime
from abc import ABC, abstractmethod

from .SimDLL import SimDLL
from .DataLogger_V1 import DataLogger
from .DasPlotter import DasPlotter

class dasSim(ABC):
    """Base class for power system simulation with configurable DLL and IO structures"""
    def __init__(self, dll_path: str, duration: float, dt: float, logdir = './logs'):
        """
        Initialize simulation base class
        
        Args:
            dll_path (str): Path to the DLL file
            duration (float): Simulation duration in seconds
            dt (float): Time step size in seconds
            logdir (str): Directory for log files
        """
        # logging.basicConfig(level=logging.DEBUG) # Set log level


        self.step_count = 0
        self.dt = dt
        self.duration = duration
        self.step_max = int(self.duration/self.dt)
        self.timeArr = np.linspace(0, self.duration, self.step_max)

        # Initialize input/output structures (must be set by the derived class)
        self.setIO()  # sets self.ExtU_T and self.ExtY_T

        # Initialize simulation model
        self.model = SimDLL(dll_path, 
                            inputStruct = self.ExtU_T, 
                            outputStruct = self.ExtY_T,
                            dt=dt )
        


        # Initialize RL action mapping (default empty if not overridden)
        self.setRlActionMapping()
        if not hasattr(self, 'rl_action_config'):
            self.rl_action_config = {}


        # Create datalog directory
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.logdir = os.path.join(logdir, timestamp)
        os.makedirs(self.logdir, exist_ok=True)
        ## Datalogging
        # self.logdir = logdir
        self.logger = DataLogger(duration=duration, sampling_freq=1/dt, save_dir=self.logdir)
        # Add buffers based on ExtY_T structure
        self.logger_buffers = self._get_buffer_config_from_ExtY()
        for buffer_name, buffer_shape in self.logger_buffers.items():
            self.logger.add_buffer(buffer_name, buffer_shape)

        # Generalized Logging Configuration
        self.setLoggingConfig()
        # Add output buffers based on logging config
        self._setup_logging_buffers()
        

    def setLoggingConfig(self):
        """
        Default logging configuration. Should be overridden by derived class.
        Structure:
        {
            'outputs': ['output_var1', 'output_var2'],  # List of output variables to log
            'observations': True/False,  # Whether to log observation data
            'rewards': True/False,       # Whether to log reward data
            'actions': True/False        # Whether to log RL actions
        }
        """
        self.logging_config = {
            'outputs': [],  # Empty list means no outputs will be logged
            'observations': False,
            'rewards': False,
            'actions': False
        }


    def _get_buffer_config_from_ExtY(self):
        """Extract buffer configurations from ExtY_T structure for automatic log buffer"""
        buffer_config = {}
        
        # Iterate through the _fields_ of ExtY_T
        for field_name, field_type in self.ExtY_T._fields_:
            # Check if field is an array type
            if hasattr(field_type, '_length_'):
                # Get the array size
                buffer_size = field_type._length_
                buffer_config[field_name] = (buffer_size,)
                
        return buffer_config
    
    def _get_observation_shape(self):
        """Calculate observation shape from ObsPlotter datamap"""
        datamap = self.SetObsPlotter()
        
        # Get all indices used in the datamap
        all_indices = []
        for indices in datamap.values():
            if isinstance(indices, list):
                all_indices.extend(indices)
            else:
                all_indices.append(indices)
        
        # The observation size is the maximum index + 1
        # (since indices are 0-based)
        obs_size = max(all_indices) + 1
        return obs_size
    
    def get_action_shape(self):
        total_actions = 1
        if hasattr(self, 'rl_action_config'):
            total_actions = sum(len(cfg.get('indices', [])) for cfg in self.rl_action_config.values())
        return total_actions
    
    def _setup_logging_buffers(self):
        """Set up logging buffers based on configuration"""
        # Set up output buffers
        if hasattr(self.ExtY_T, '_fields_'):
            for field_name, field_type in self.ExtY_T._fields_:
                if field_name in self.logging_config['outputs']:
                    if hasattr(field_type, '_length_'):
                        buffer_size = field_type._length_
                        self.logger.add_buffer(field_name, (buffer_size,))

        # Set up observation buffer if enabled
        obs_len = self._get_observation_shape()

        if self.logging_config['observations']:
            self.logger.add_buffer('observations', (obs_len,))

        # Set up reward buffer if enabled
        if self.logging_config['rewards']:
            self.logger.add_buffer('rewards', (1,))

        # Set up action buffer if enabled
        if self.logging_config['actions']:
            total_actions = sum(len(config['indices']) for config in self.rl_action_config.values())
            self.logger.add_buffer('actions', (total_actions,))
    
    @abstractmethod
    def get_observation_shape(self):
        """
        Return the shape of the observation space.
        Should be implemented by derived class if observations are being logged.
        """
        return []


    @abstractmethod
    def setIO(self):
        """Define input/output structures for the DLL. Must be implemented by child classes."""
        pass

    @abstractmethod
    def setInput(self):
        pass

    def setRlActionMapping(self):
        """
        Define RL action mapping.
        Can be overridden by child classes.
        Default implementation sets an empty mapping.
        """
        self.rl_action_config = {}

    def apply_rl_action(self, action):
        """
        Apply RL agent's actions to the specified input indices
        Args:
            action: numpy array of actions from RL agent
            source: https://claude.ai/chat/ae907ebd-3e61-4504-a963-ca4f201a33c2
        """

        if not hasattr(self, 'rl_action_config'):
            raise ValueError("RL action configuration not defined in derived class")
        
        expected_length = sum(len(config.get('indices', [])) for config in self.rl_action_config.values())
        if len(action) < expected_length:
            raise ValueError(f"Expected at least {expected_length} actions, got {len(action)}")
        
        if not hasattr(self, 'current_actions'):
            self.current_actions = {}
            
        # Counter to track which action we're currently processing
        action_counter = 0
        
        # For each variable in RL config (e.g., 'gfl_cmd')
        for var_name, config in self.rl_action_config.items():
            # Get indices for this variable (e.g., [5, 6] for 'gfl_cmd')
            indices = config['indices']
            
            # Create empty dict for this variable if it doesn't exist
            if var_name not in self.current_actions:
                self.current_actions[var_name] = {}
            
            # For each index in this variable's configuration
            for idx in indices:
                # Store the action value with its corresponding index
                self.current_actions[var_name][idx] = action[action_counter]
                action_counter += 1

    def map_array_to_dict(self, dataArr, dictMap):
        """Helper to map array values to dictionary based on a provided mapping."""
        variables = {name: dataArr[idx] for name, idx in dictMap.items()}
        return variables
    
    # @abstractmethod
    def calculateReward(self, outputs, action):
        """Default reward calculation. Can be overridden by child classes."""
        return 0
    
    @abstractmethod
    def setResetInput(self):
        pass



    def reset_sim(self):
        print("<Resetting Simulation>")
        inputData = self.setResetInput()
        self.step_count = 0 
        for step in range(200):
            time = self.step_count*self.dt
            dll_inputs = self.model.generate_inputs_for_time(inputData, time)
            outputs = self.model.step(dll_inputs)

            self.step_count += 1

        self.step_count = 0 
        # Resetting datalogger counter and buffers
        self.logger.reset()

    def one_step(self, rl_action=None ):
        """Execute one simulation step"""

        if rl_action is not None:
            self.apply_rl_action(rl_action)

        # Get input from derived class
        inputData = self.setInput() 

        # Apply stored RL actions to input
        if hasattr(self, 'current_actions'):
            for var_name, actions in self.current_actions.items():
                for idx, value in actions.items():
                    inputData[var_name][idx] = value

        # Convert raw input with step function into actual values
        time = self.step_count*self.dt
        dll_inputs = self.model.generate_inputs_for_time(inputData, time)
        outputs = self.model.step(dll_inputs)
        # print(outputs)
        logging.info("Step %s: Outputs: %s", self.step_count, outputs)

    
        # Automatically log all debug buffers based on ExtY_T structure
        for buffer_name, _ in self.ExtY_T._fields_:
            if buffer_name in outputs:
                # print(f"Logging {buffer_name}")
                self.logger.log(buffer_name, np.array(outputs[buffer_name]))
            else:
                logging.warning("%s not found in outputs for logging.", buffer_name)

        self.logger.step() # increment the logger counter
        self.step_count += 1

        return outputs
    
    def one_step_rl(self, rl_action=None):
        """Execute one simulation step with configurable logging"""
        observations = None
        reward = None
        
        if rl_action is not None:
            self.apply_rl_action(rl_action)
            if self.logging_config['actions']:
                self.logger.log('actions', np.array(rl_action))

        # Get input and run simulation step
        inputData = self.setInput()
        if hasattr(self, 'current_actions'):
            for var_name, actions in self.current_actions.items():
                for idx, value in actions.items():
                    inputData[var_name][idx] = value

        time = self.step_count * self.dt
        dll_inputs = self.model.generate_inputs_for_time(inputData, time)
        outputs = self.model.step(dll_inputs)

        # Log configured outputs
        for buffer_name in self.logging_config['outputs']:
            if buffer_name in outputs:
                self.logger.log(buffer_name, np.array(outputs[buffer_name]))

        # Always calculate observations but only log if configured
        observations = self.setObservation(outputs)
        if self.logging_config['observations']:
            self.logger.log('observations', observations)

        # Always calculate reward if action provided but only log if configured
        if rl_action is not None:
            reward = self.calculateReward(outputs, rl_action)
            if self.logging_config['rewards']:
                self.logger.log('rewards', np.array([reward]))

        self.logger.step()
        self.step_count += 1

        return observations, reward

    def run(self):
        self.step_count = 0
        # self.duration = duration
        # self.step_max = int(self.duration/self.dt)
        self.reset_sim()
        for step in range(self.step_max):
        # print(step)
            # time = step*self.dt
            self.one_step()

    @abstractmethod
    def setOutputPlotter(self):
        """Return a datamap configuration for plotting. Must be implemented by child classes."""
        pass



    def plot(self, mode='show', format='png'):
        """Plot the logged simulation data."""
        # os.makedirs(self.logdir, exist_ok=True)

        # Use the already available logger_buffers configuration
        buffer_names = list(self.logger_buffers.keys())
        
        # Create dataset from all available buffers
        dataset = [self.logger.buffers[buffer_name] for buffer_name in buffer_names]
        
        # Get plot configuration from derived class
        datamap = self.setOutputPlotter()
        
        # Create plotter instance
        dp = DasPlotter(save_folder=self.logdir, mode=mode, format=format)
        
        # Generate filename based on buffer names
        # fname = f"{'-'.join(buffer_names)}.{format}"
        fname = f"{'-'.join(buffer_names)}"
        print(f"Plotting buffers: {', '.join(buffer_names)}")
        # print(self.logger.buffers)
        
        dp.plot(datamap, dataset, self.timeArr, title=fname)

    def plot_rl(self, mode='save', format='png'):
        """
        Plot logged data organized into subfolders by data type:
        - outputs/
        - observations/
        - rewards/
        - actions/
        """

        # Create subfolders
        plot_folders = {
            'outputs': os.path.join(self.logdir, 'outputs'),
            'observations': os.path.join(self.logdir, 'observations'),
            'actions': os.path.join(self.logdir, 'actions')
        }
        
        for folder in plot_folders.values():
            os.makedirs(folder, exist_ok=True)

        # Get all available buffers
        buffer_names = list(self.logger.buffers.keys())
        
        # Categorize buffers
        output_buffers = []
        other_buffers = {
            'observations': ['observations'],
            'rewards': ['rewards'],
            'actions': ['actions']
        }


        # Identify output buffers
        if hasattr(self.ExtY_T, '_fields_'):
            output_buffers = [field[0] for field in self.ExtY_T._fields_]

        # Plot outputs
        if output_buffers:
            output_data = []
            output_names = []
            for buffer in output_buffers:
                if buffer in self.logger.buffers:
                    output_data.append(self.logger.buffers[buffer])
                    output_names.append(buffer)
            
            if output_data:
                dp = DasPlotter(save_folder=plot_folders['outputs'], mode=mode, format=format)
                datamap = self.setOutputPlotter()  # Get plot configuration from derived class
                dp.plot(datamap, output_data, self.timeArr, title='outputs')
        
        # Plot observations using the same pattern
        if 'observations' in self.logger.buffers:
            obs_data = [self.logger.buffers['observations']]
            dp = DasPlotter(save_folder=plot_folders['observations'], mode=mode, format=format)
            datamap = self.SetObsPlotter()  # Use the existing ObsPlotter
            dp.plot(datamap, obs_data, self.timeArr, title='observations')

        # Plot actions using the same pattern
        if 'actions' in self.logger.buffers:
            action_data = [self.logger.buffers['actions']]
            dp = DasPlotter(save_folder=plot_folders['actions'], mode=mode, format=format)
            datamap = {
                "time": 0,
                "actions": list(range(len(action_data[0][0])))
            }
            dp.plot(datamap, action_data, self.timeArr, title='actions')
import os
import sys
import ctypes
import numpy as np

# Adding root directory to python path to access 
# Other libraries (IBRGym)
# sys.path.append(os.path.abspath("..")) 
from controlrl import dasSim
import logging


# from Integrator_v1 import Integrator
# from LPF_V1 import LPF

from controlrl import Integrator, LPF

class ModelTwoIBR(dasSim):
    
    def __init__(self, dll_path: str, duration: float, dt: float, logdir='./logs'):
        super().__init__(dll_path, duration, dt, logdir)
        
        self.integrator = Integrator(initial_value=0.0, limit=10.0)
        self.LFP = LPF(alpha = 0.1, initial_value=0.0)


    def setIO(self):
        """Define input/output structures specific to this simulation"""
        class ExtU_T(ctypes.Structure):
            _fields_ = [
                       ("gfm_cmd", ctypes.c_float * 7),
                       ("gfm_param", ctypes.c_float * 15),
                       ("gfl_cmd", ctypes.c_float * 7),
                       ("gfl_param", ctypes.c_float * 15)]
            
        class ExtY_T(ctypes.Structure):
            _fields_ = [("gfm_debug", ctypes.c_double * 20),
                       ("gfl_debug", ctypes.c_double * 20)]
            
        self.ExtU_T = ExtU_T
        self.ExtY_T = ExtY_T

        self.gfl_debug_mapping = {
            "clock": 0,
            "Va": 1,
            "Vb": 2,
            "Vc": 3,
            "Ia": 4,
            "Ib": 5,
            "Ic": 6,
            "Pgen": 7,
            "Qgen": 8,
            "Freq": 9,
            "wt": 10,
            "Vd_ref": 11,
            "Vq_ref": 12,
            "Vd": 13,
            "Vq": 14,
            "iLd_ref": 15,
            "iLq_ref": 16,
            "iLd": 17,
            "iLq": 18,
            "Vdc": 19
        }


    

    def setInput(self):
        """Set input values for the simulation"""
        input = {
            'gfm_cmd' : [
                1,  # GFM mode
                {'step_time': 0, 'initial': 0.0, 'final': 1} ,  # ena
                1, # Pref
                0,   # Qref
                1,   #Vref
                0,   #Ud
                0    #Uq
            ],
            'gfm_param': [2.0, 2.0, 0.35, 25, 0.2, 0.1, 5, 0.05, 0, 0, 0, 0, 0, 0 ,0 ],

            'gfl_cmd': [
                5, # 2: GFL mode | 5: GFL tune I mode
                {'step_time': 0.5, 'initial': 0.0, 'final': 1} ,  # ena
                0.5, # Pref
                0,   #Qref
                1,   #Vref
                0,   #Ud
                0    #Uq
            ],
            'gfl_param': [2.0, 2.0, 0.35, 25, 1, 10, 5, 0.05, 0, 0, 0, 0, 0, 0 ,0 ]
        }

        return input
    
    def setResetInput(self):
        # Reset config is same as input config. Only difference is, just need to disable the inverter enable signal.

        input = {
            'gfm_cmd' : [
                1,  # GFM mode
                {'step_time': 0, 'initial': 0.0, 'final': 0} ,  # ena
                0.5, # Pref
                0,   # Qref
                1,   #Vref
                0,   #Ud
                0    #Uq
            ],
            'gfm_param': [2.0, 2.0, 0.35, 25, 0.2, 0.1, 5, 0.05, 0, 0, 0, 0, 0, 0 ,0 ],
            'gfl_cmd': [
                2, # GFL mode
                {'step_time': 0, 'initial': 0.0, 'final': 0} ,  # ena
                0.5, # Pref
                0,   #Qref
                1,   #Vref
                0,   #Ud
                0    #Uq
            ],
            'gfl_param': [2.0, 2.0, 0.35, 25, 1, 10, 5, 0.05, 0, 0, 0, 0, 0, 0 ,0 ]
        }

        ## Reset integrator
        self.integrator.reset()
        ## Reset LPF
        self.LFP.reset()
        
        return input

    
    def setRlActionMapping(self):
        print("Mapping RL Action")
        self.rl_action_config = {
            'gfl_cmd': {
                'indices': [5, 6],  # indices that RL agent will control
                'bounds': [  # optional bounds for each action
                    (-1.2, 1.2),  # bounds for index 5
                    (-1.2, 1.2)   # bounds for index 6
                ]
            },
        }

   
    def calculateReward(self, outputs, action):
        gfl_debug = outputs['gfl_debug']
        if gfl_debug is None:
            logging.error("gfl_debug not found in outputs; cannot calculate reward.")
            return 0

        variables =self.map_array_to_dict(gfl_debug, self.gfl_debug_mapping)
        # logging.info(variables)

        iLd = variables["iLd"]
        iLq = variables["iLq"]

        # Vd = variables["Vd"]
        # Vq = variables["Vq"]
        
        iLd_ref = variables["iLd_ref"]
        iLq_ref = variables["iLq_ref"]
        

        iLd_error = iLd_ref - iLd
        iLq_error = iLq_ref - iLq

        # Apply Filter to actions
        Ud_f = self.LFP.filter('Ud',action[0])
        Uq_f = self.LFP.filter('Uq',action[1])

        Udq_f = np.array([Ud_f, Uq_f])
        ac_penalty = np.abs(action - Udq_f)
        ac_penalty_sum = np.sum(ac_penalty)

        # Penalize squared errors
        reward = (-1) * (iLd_error**2 + iLq_error**2)  
        # Penalize large actions
        reward += (-0.1) * (action[0]**2 + action[1]**2)
        reward += (-5) * ac_penalty_sum  # Increase this coefficient to 

        if variables['Pgen'] < 0:
            reward += -1 * abs(variables['Pgen'] )
        if variables['Qgen'] < 0:
            reward += -1 * abs(variables['Qgen'])
            
        return reward
    
    def setObservation(self, outputs):
        gfl_debug = outputs['gfl_debug']
        if gfl_debug is None:
            logging.error("gfl_debug not found in outputs; cannot calculate reward.")
            return 0

        variables = self.map_array_to_dict(gfl_debug, self.gfl_debug_mapping)
        # print(variables)

        iLd = variables["iLd"]
        iLq = variables["iLq"]

        Vd = variables["Vd"]
        Vq = variables["Vq"]
        
        iLd_ref = variables["iLd_ref"]
        iLq_ref = variables["iLq_ref"]
        

        iLd_error = iLd_ref - iLd
        iLq_error = iLq_ref - iLq

        iLd_error_int = self.integrator.integrate('ild_err', iLd_error, self.dt, reset_signal=False)

        iLq_error_int = self.integrator.integrate('ilq_err', iLd_error, self.dt, reset_signal=False)

        observations = np.array([iLd_error,iLd_error_int, 
                                 iLq_error, iLq_error_int,
                                 Vd, Vq, iLd, iLq],
                                   dtype=np.float32)
        
        return observations
    
    def setLoggingConfig(self):
        """Configure which variables to log"""
        self.logging_config = {
            'outputs': ['gfm_debug','gfl_debug'],  # Only log GFL debug outputs
            'observations': True,     # Log observation data
            'rewards': False,         # Log reward data
            'actions': False          # Log RL actions
        }
    
    def setOutputPlotter(self):
        datamap = {
            "time": 0,
            "Pgen": [7],
            "Qgen": [8],
            "Freq": [9],
            "Vd": [13],
            "Vq": [14],
            "Id": [17],
            "Iq": [18],
            "Vga": [19],
            "Udq": [4, 5]
        }
        return datamap


    def SetObsPlotter(self):
        datamap = {
            "iLd_error": [0],
            "int_ild_error": [1],
            "iLq_error": [2],
            "int_ilq_error": [3],
            "Vdq": [4, 5],
            "iLdq": [6,7]
        }

        return datamap
    
    def get_observation_shape(self):
        """Return the shape of the observation space"""
        return [8]  # Based on the 8 values in setObservation method
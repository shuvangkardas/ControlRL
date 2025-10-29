

import numpy as np
import os
from datetime import datetime

class DataLogger:
    def __init__(self, duration, sampling_freq=24000, save_dir='./logs'):
        """
        Initialize data logger with fixed buffer size
        
        Args:
            duration (float): Duration in seconds
            sampling_freq (int): Sampling frequency in Hz
            save_dir (str): Directory to save data
        """
        self.sampling_freq = sampling_freq
        self.duration = duration
        self.save_dir = save_dir
        
        # Calculate buffer size
        self.max_steps = int(duration * sampling_freq)
        
        # Create buffers
        self.buffers = {}
        self.current_step = 0
        self.episode_count = 0
        
        # Create save directory with timestamp
        # timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.log_dir = save_dir
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
        # os.makedirs(self.log_dir, exist_ok=True)
    
    def add_buffer(self, name, shape):
        """
        Add a new buffer to store data
        
        Args:
            name (str): Name of the buffer
            shape (tuple): Shape of data at each timestep
        """
        # Create buffer with shape (max_steps, *data_shape)
        buffer_shape = (self.max_steps,) + shape
        self.buffers[name] = np.zeros(buffer_shape)
    
    def log(self, name, data):
        """
        Log data to specified buffer
        
        Args:
            name (str): Name of the buffer
            data (np.ndarray): Data to log
        """
        if self.current_step < self.max_steps:
            self.buffers[name][self.current_step] = data
    
    def step(self):
        """Increment step counter"""
        self.current_step += 1
    
    def save(self, suffix=''):
        """Save all buffers to .npy files"""
        # Create episode directory
        episode_dir = os.path.join(self.log_dir, f'episode_{self.episode_count}{suffix}')
        os.makedirs(episode_dir, exist_ok=True)
        
        # Save each buffer
        for name, data in self.buffers.items():
            # Only save up to current_step
            save_data = data[:self.current_step]
            np.save(os.path.join(episode_dir, f'{name}.npy'), save_data)
        
        self.episode_count += 1
    
    def reset(self):
        """Reset all buffers and step counter"""
        print("Resetting datalogger")
        self.current_step = 0
        for name in self.buffers:
            self.buffers[name].fill(0)
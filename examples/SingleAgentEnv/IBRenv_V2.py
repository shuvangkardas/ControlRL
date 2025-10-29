
import os
import ctypes
import numpy as np

import gymnasium as gym
from gymnasium import spaces


from ModelTwoIBR_V1 import ModelTwoIBR

class IBRGym(gym.Env):
    def __init__(self, sim):
        super(IBRGym, self).__init__()
        print("IBRGym V0.1.0")
        
        # Pass the EMT simulation model
        self.sim = sim

    
        # Define a 2-dimensional action space with "infinite" bounds approximated by max_val.
        max_val = np.finfo(np.float32).max
        min_val = -np.finfo(np.float32).max

        action_len = self.sim.get_action_shape()

        self.action_space = spaces.Box(low=np.full((action_len,), -1.2, dtype=np.float32),
                                    high=np.full((action_len,), 1.2, dtype=np.float32),
                                    dtype=np.float32)

        # Define an 8-dimensional observation space with "infinite" bounds approximated similarly.
        self.obs_len = self.sim._get_observation_shape()
        self.observation_space = spaces.Box(low=np.full((self.obs_len,), -10, dtype=np.float32),
                                            high=np.full((self.obs_len,), 10, dtype=np.float32),
                                            dtype=np.float32)

        print("Env created")

    def step(self, action = [0,0]):
        
        observations, reward = self.sim.one_step_rl(action)
        
        terminated = self.sim.step_count >= self.sim.step_max
        truncated = False

        # Check for episode end
        if terminated is True:
            self.sim.plot_rl(mode='save')

        info = {
        'myreward': reward,
        'actions': action[0]
        }
        return observations, reward, terminated, truncated, info
    
    def reset(self, seed=None, options=None):
        """Reset the state of the environment to an initial state"""
        super().reset(seed=seed)
        print("Resetting environment")

        # Reset sim
        self.sim.reset_sim()

        # initial_observation = np.array([0, 0, 0, 0,0,0,0,0], dtype=np.float32)
        initial_observation = np.zeros(self.obs_len, dtype=np.float32)


        info = {}

        return initial_observation, info
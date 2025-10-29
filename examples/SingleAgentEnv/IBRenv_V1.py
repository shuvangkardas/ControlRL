
import os
import ctypes
import numpy as np

import gymnasium as gym
from gymnasium import spaces


from ModelTwoIBR_V1 import ModelTwoIBR

class IBRGym(gym.Env):
    def __init__(self, duration=1):
        super(IBRGym, self).__init__()
        print("IBRGym V1")


        dll_path = "./DLL_2025_02_09/IBR_v1_win64.dll"
        self.IBR = ModelTwoIBR(
            dll_path = dll_path,
            duration = 2.0,
            dt = 1/24e3)
        

        ## Action and observation spaces
        self.action_space = spaces.Box(low=np.array([-1.2, -1.2]), high=np.array([1.2, 1.2]), dtype=np.float32)

        #obs  lower bounds
        low = np.array([-10, -10, -10, -10,-10, -10, -10, -10])  
        #obs  higher bounds
        high = np.array([10, 10, 10, 10,10, 10, 10, 10,])   
        self.observation_space = spaces.Box(low=low, high=high, dtype=np.float32)

        print("Env created")

    def step(self, action = [0,0]):
        
        outputs = self.IBR.one_step(action)

        reward = self.IBR.calculateReward(outputs, action)

        observations = self.IBR.setObservation(outputs)

        terminated = self.IBR.step_count >= self.IBR.step_max
        truncated = False

        # Check for episode end
        if terminated is True:
            self.IBR.plot(mode='save')

        info = {
        'myreward': reward,
        'actions': action[0]
        }
        return observations, reward, terminated, truncated, info
    
    def reset(self, seed=None, options=None):
        """Reset the state of the environment to an initial state"""
        super().reset(seed=seed)
        print("Resetting environment")

        # Reset model
        self.IBR.reset_sim()

        initial_observation = np.array([0, 0, 0, 0,0,0,0,0], dtype=np.float32)
        info = {}

        return initial_observation, info
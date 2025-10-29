import os
import numpy as np
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.logger import Logger, configure
import matplotlib.pyplot as plt
from stable_baselines3.common.logger import Figure
import torch


# Tensorboard related
from tensorboard import program
import psutil
import socket
import logging
import time


class TensorboardCallback(BaseCallback):
    def __init__(self, env, verbose=0):
        super(TensorboardCallback, self).__init__(verbose)
        self.env = env
        self.episode_count = 0
        self.fig_size = (10, 5)
        self.value_estimates = []

    def _on_step(self) -> bool:
        done = self.locals.get('dones', [False])[0]

        # save data after each episode
        if done:
            self.episode_count += 1
            # self.log_episode_data()

        # Accumulate reward
        if 'rewards' in self.locals:
            # self.episode_rewards.append(self.locals['rewards'][0])
            self.logger.record('main/reward_mean', self.locals['rewards'][0])

        # Log policy parameters. Custom policy implement get_logging_data() method.This methods returs loggable data as a dictionary
        logging_data = self.model.policy.get_logging_data()
        for key, value in logging_data.items():
            self.logger.record(key, value)

    

        
        return True

    
def RunTensorboard(logdir='./logs', port=6006):
    """
    Start TensorBoard if not already running.
    
    Args:
        logdir (str): Directory containing the logs (default: './logs')
        port (int): Port to run TensorBoard on (default: 6006)
        
    Returns:
        str or None: TensorBoard URL if successful, None if failed
    """
    try:
        # Check if TensorBoard is already running for this directory
        for proc in psutil.process_iter(['name', 'cmdline']):
            try:
                if proc.info['name'] == 'python' and proc.info['cmdline']:
                    cmdline = ' '.join(proc.info['cmdline'])
                    if 'tensorboard' in cmdline and f'--logdir {logdir}' in cmdline:
                        print(f"TensorBoard is already running for directory: {logdir}")
                        return f"http://localhost:{port}"
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        # Check if port is available
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            sock.bind(('localhost', port))
        except socket.error:
            print(f"Port {port} is in use, trying next port")
            port += 1
        finally:
            sock.close()

        # Start TensorBoard
        print(f"Starting TensorBoard for directory: {logdir}")
        tb = program.TensorBoard()
        tb.configure(argv=[None, '--logdir', logdir, '--port', str(port)])
        url = tb.launch()
        
        # Wait briefly to ensure TensorBoard starts
        time.sleep(3)
        print(f"TensorBoard started successfully at: {url}")
        return url

    except Exception as e:
        print(f"Failed to start TensorBoard: {str(e)}")
        return None
import numpy as np

class LPF:
    def __init__(self, alpha, initial_value=None):
        """
        Initialize the self-sufficient low-pass filter.
        
        Parameters:
            alpha (float): Smoothing factor between 0 and 1.
            initial_value (optional): The starting value for each channel. If None,
                                      the first input value will be used as the initial state.
        """
        self.alpha = alpha
        self.initial_value = initial_value
        self._states = {}  # Internal cache: key -> previous filtered value

    def filter(self, key, new_value):
        """
        Filter a new value for the specified channel using a low-pass filter.
        
        If the channel does not exist, it is initialized with self.initial_value if provided,
        or with new_value on the first call.
        
        The filter equation is:
            filtered_value = alpha * new_value + (1 - alpha) * previous_value
        
        Parameters:
            key: Identifier for the filter channel.
            new_value (float): The new input value.
            
        Returns:
            float: The updated (filtered) value.
        """
        if key not in self._states:
            # If no previous state exists, initialize it.
            self._states[key] = self.initial_value if self.initial_value is not None else new_value
        
        # Apply low-pass filtering
        prev_value = self._states[key]
        filtered_value = self.alpha * new_value + (1 - self.alpha) * prev_value
        self._states[key] = filtered_value
        return filtered_value

    def reset(self, key=None, value=None):
        """
        Reset the filter state.
        
        Parameters:
            key: Identifier for the channel to reset. If None, reset all channels.
            value: Value to reset to. If not provided, uses self.initial_value.
        """
        if key is None:
            # Reset all channels
            for k in self._states.keys():
                self._states[k] = value if value is not None else self.initial_value
            print("All low pass filter channels have been reset.")
        else:
            self._states[key] = value if value is not None else self.initial_value
            print(f"Low pass filter for key '{key}' has been reset.")

    def get_state(self, key):
        """
        Retrieve the current state (filtered value) for a given channel.
        
        If the channel doesn't exist, it is initialized using self.initial_value.
        """
        if key not in self._states:
            self._states[key] = self.initial_value
        return self._states[key]
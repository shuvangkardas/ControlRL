import numpy as np

class Integrator:
    def __init__(self, initial_value=0.0, limit=10.0):
        """
        Initialize the self-sufficient integrator.
        
        Parameters:
            initial_value (float): The starting value for each integration channel.
            limit (float): The anti-windup limit applied to the integrated value.
        """
        self.initial_value = initial_value
        self.limit = limit
        self._states = {}  # Internal cache for each channel's state

    def _create_state(self, key):
        """Create a new state for the given key."""
        self._states[key] = {
            'value': self.initial_value,
            'previous_reset': False
        }

    def integrate(self, key, input_value, dt, reset_signal):
        """
        Integrate the input value for the specified channel (key).
        
        Automatically creates the channel's state if it doesn't exist.
        Performs a rising edge reset if reset_signal is True and the previous signal was False.
        Applies an anti-windup mechanism by clamping the value between -limit and limit.
        
        Parameters:
            key: Identifier for the integration channel.
            input_value (float): Input signal to integrate.
            dt (float): Time step.
            reset_signal (bool): True to trigger a reset on a rising edge.
        
        Returns:
            float: The updated integrated value.
        """
        if key not in self._states:
            self._create_state(key)
        state = self._states[key]
        
        if reset_signal and not state['previous_reset']:
            state['value'] = self.initial_value
            print(f"Reset performed for key '{key}'.")
        else:
            new_value = state['value'] + input_value * dt
            state['value'] = np.clip(new_value, -self.limit, self.limit)
        
        state['previous_reset'] = reset_signal
        return state['value']

    def reset(self, key=None):
        """
        Reset the integrator state.
        
        Parameters:
            key: If provided, only resets the specified channel.
                 Otherwise, resets all channels.
        """
        if key is None:
            for k in self._states.keys():
                self._states[k]['value'] = self.initial_value
                self._states[k]['previous_reset'] = False
            print("All integrator states have been reset.")
        else:
            if key in self._states:
                self._states[key]['value'] = self.initial_value
                self._states[key]['previous_reset'] = False
                print(f"Integrator state for key '{key}' has been reset.")
            else:
                self._create_state(key)
                print(f"Integrator state for key '{key}' created and reset.")

    def get_state(self, key):
        """
        Retrieve the current integrated value for a given key.
        If the key does not exist, it is created.
        """
        if key not in self._states:
            self._create_state(key)
        return self._states[key]['value']


# def validate_integrator():
#     """
#     Run a series of tests to validate the SelfSufficientIntegrator functionality.
#     """
#     # Create an integrator instance.
#     integrator = Integrator(initial_value=0.0, limit=10.0)
#     key = 'test_channel'
#     dt = 0.1
#     input_value = 1.0

#     # 1. Test basic integration (without reset).
#     # Starting from 0.0, one step should yield 0.1.
#     value = integrator.integrate(key, input_value, dt, reset_signal=False)
#     assert np.isclose(value, 0.1), f"Expected 0.1, got {value}"

#     # 2. Continue integration for enough steps to exceed the limit.
#     steps_to_limit = int(np.ceil(integrator.limit / (input_value * dt)))
#     for _ in range(steps_to_limit + 10):  # a few extra steps to ensure clipping
#         value = integrator.integrate(key, input_value, dt, reset_signal=False)
#     assert np.isclose(value, integrator.limit), f"Anti-windup failed. Expected {integrator.limit}, got {value}"

#     # 3. Test rising edge reset.
#     # First, ensure a call with reset_signal=False to set the flag.
#     _ = integrator.integrate(key, input_value, dt, reset_signal=False)
#     # Now, send a rising edge reset (reset_signal transitions from False to True).
#     value = integrator.integrate(key, input_value, dt, reset_signal=True)
#     assert value == 0.0, f"Reset failed. Expected 0.0 after reset, got {value}"

#     # 4. Test that multiple channels maintain independent states.
#     key1 = 'channel1'
#     key2 = 'channel2'
#     val1 = integrator.integrate(key1, 2.0, dt, reset_signal=False)
#     val2 = integrator.integrate(key2, 3.0, dt, reset_signal=False)
#     assert not np.isclose(val1, val2), "Different channels should maintain independent states."

#     # 5. Test the reset method for a specific key.
#     integrator.integrate(key1, 2.0, dt, reset_signal=False)  # Change state
#     integrator.reset(key1)
#     reset_val = integrator.get_state(key1)
#     assert reset_val == 0.0, f"Reset for key '{key1}' failed. Expected 0.0, got {reset_val}"

#     # 6. Test the reset method for all keys.
#     integrator.integrate(key2, 3.0, dt, reset_signal=False)  # Change state
#     integrator.reset()
#     reset_val2 = integrator.get_state(key2)
#     assert reset_val2 == 0.0, f"Global reset failed for key '{key2}'. Expected 0.0, got {reset_val2}"

#     print("All integrator tests passed.")


# if __name__ == '__main__':
#     validate_integrator()

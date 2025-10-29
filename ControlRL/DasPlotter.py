import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime


#module for zoom plot
from matplotlib.backends.backend_svg import FigureCanvasSVG
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import tkinter as tk

# ## Module for CSV
# import inspect

# For saving data in pickle format
import pickle


class DasPlotter:
    def __init__(self, save_folder=None, mode='show', format = 'png', orientation='grid'):
        self.save_folder = save_folder if save_folder else os.path.join(".", "logs", "dp")
        # Set default save directory to "./logs/dp" if not provided
        # if save_folder is None:
        #     self.save_folder = os.path.join(".", "logs", "dp")

        self.mode = mode.lower()
        self.format = format.lower()
        self.orientation = orientation.lower()
        if not os.path.exists(self.save_folder):
            os.makedirs(self.save_folder)

    def plot(self, datamap, datasets, common_time=None, title=None):
        num_plots = len([key for key in datamap if key != "time"])
        
        if self.orientation == 'vertical':
            num_rows, num_cols = num_plots, 1
        elif self.orientation == 'grid':
            num_rows, num_cols = self.determine_plot_layout(num_plots)
        else:
            raise ValueError("Invalid orientation. Use 'vertical' or 'grid'.")
        
        fig, axs = plt.subplots(num_rows, num_cols, figsize=(4*num_cols, 2.5*num_rows))
        
        if title:
            fig.suptitle(title, fontsize=12)
        
        axs = np.array(axs).flatten()
        
        plot_index = 0
        for key, value in datamap.items():
            if key == "time" or plot_index >= len(axs):
                continue
            
            ax = axs[plot_index]
            for i, data in enumerate(datasets):
                if common_time is not None:
                    time = common_time
                elif "time" in datamap:
                    time = data[:, datamap["time"]]
                else:
                    time = np.arange(len(data))
                
                if isinstance(value, list):
                    for j, idx in enumerate(value):
                        label = f"{key}[{j}]" if len(datasets) == 1 else f"{key}[{j}] {i+1}"
                        ax.plot(time, data[:, idx], label=label)
                else:
                    label = key if len(datasets) == 1 else f"{key} {i+1}"
                    ax.plot(time, data[:, value], label=label)
            
            ax.set_title(key, fontsize=10)
            ax.set_xlabel("Time", fontsize=10)
            ax.set_ylabel("Value", fontsize=10)
            ax.tick_params(axis='both', which='major', labelsize=8)
            ax.legend(fontsize=8, loc='upper right')
            ax.grid(True)
            plot_index += 1
        
        for i in range(plot_index, len(axs)):
            fig.delaxes(axs[i])
        
        plt.tight_layout()


################### Take action based on mode and zoom selection####################

        if self.mode == 'show':
            if self.format == 'png':
                plt.show()
            elif self.format == 'zoom':
                 print('Now rendering interactive plot')
                 self._show_interactive_plot(fig)
            else:
                raise ValueError("Invalid format. Use 'png'  or 'zoom' ")
            
        elif self.mode == 'save':
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            if self.format == 'png':
                filename = f"{self.save_folder}/{'plot' if title is None else title}_{timestamp}.png"
                print(f"Saving: {filename}")
                plt.savefig(filename, format='png', bbox_inches='tight')
                # plt.savefig(filename, format='png', dpi=300, bbox_inches='tight')
            elif self.format == 'csv':
                self.save_to_csv(datamap, datasets)
            elif self.format == 'pickle':
                self.save_to_pickle(fig,)
            else:
                 raise ValueError("Invalid format. Use 'png'/'csv'/'pickle'")
        else:
            raise ValueError("Invalid mode. Use 'show' or 'save'.")
        plt.close()

    def determine_plot_layout(self, num_plots):
        if num_plots <= 3:
            return 1, num_plots
        elif num_plots == 4:
            return 2, 2
        elif num_plots <= 6:
            return 2, 3
        elif num_plots <= 9:
            return 3, 3
        else:
            rows = min(5, (num_plots + 2) // 3)
            cols = min(3, (num_plots + rows - 1) // rows)
            return rows, cols


    def _show_interactive_plot(self, fig):
        root = tk.Tk()
        root.title("Interactive Plot")
        
        canvas = FigureCanvasTkAgg(fig, master=root)
        canvas.draw()
        
        # Add navigation toolbar
        toolbar = NavigationToolbar2Tk(canvas, root)
        toolbar.update()
        
        canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        
        tk.mainloop()

    def save_to_pickle(self, fig, filename=None):
        """Save matplotlib figure as pickle"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.save_folder}/figure_{timestamp}.pkl"
        else:
            filename = os.path.join(self.save_folder, filename)
        
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        with open(filename, 'wb') as f:
            pickle.dump(fig, f)
        print(f"Saved figure to: {filename}")

    def load_pickle(self, filename):
        """Load matplotlib figure from pickle"""
        plt.close()
        with open(filename, 'rb') as f:
            fig = pickle.load(f)
        # plt.show()
        return fig

    def save_to_csv(self, datamap, datasets, common_time=None, dataset_names=None):
        """
        Save complete datasets to CSV files with optional datamap headers
        """
        if self.save_folder is None:
            self.save_folder = os.path.join(".", "logs", "dp")
        
        os.makedirs(self.save_folder, exist_ok=True)
        
        if dataset_names is None:
            dataset_names = [f"dataset_{i}" for i in range(len(datasets))]
            
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        for dataset_idx, (data, name) in enumerate(zip(datasets, dataset_names)):
            headers = []
            
            # If datamap is provided, create mapped headers first
            if datamap:
                mapped_headers = []
                for key, value in datamap.items():
                    if key != 'time':
                        if isinstance(value, list):
                            for j, idx in enumerate(value):
                                mapped_headers.append((f"{key}[{j}]", idx))
                        else:
                            mapped_headers.append((key, value))
                
                # Sort mapped headers by column index
                mapped_headers.sort(key=lambda x: x[1])
                
                # Create full header list with generic names for unmapped columns
                column_indices_mapped = set(idx for _, idx in mapped_headers)
                for i in range(data.shape[1]):
                    if i in column_indices_mapped:
                        header = next(name for name, idx in mapped_headers if idx == i)
                    else:
                        header = f"col_{i}"
                    headers.append(header)
            else:
                # If no datamap, use generic column names
                headers = [f"col_{i}" for i in range(data.shape[1])]
            
            # Add time column if provided
            if common_time is not None:
                csv_data = np.column_stack([common_time, data])
                headers.insert(0, 'time')
            else:
                csv_data = data
                
            filename = f"{self.save_folder}/{name}_{timestamp}.csv"
            np.savetxt(filename, csv_data, delimiter=',', header=','.join(headers), comments='')
            print(f"Saved {name} to: {filename}")


#####################################################################
    # def save_to_csv(self, datamap, datasets, common_time=None):
    #     """
    #     Save datasets to CSV using variable names extracted from the environment
    #     """
    #     if self.save_folder is None:
    #         self.save_folder = os.path.join(".", "logs", "dp")
        
    #     os.makedirs(self.save_folder, exist_ok=True)
        
    #     # Find environment where datasets are stored
    #     frame = inspect.currentframe()
    #     try:
    #         calling_frame = frame.f_back
    #         calling_vars = calling_frame.f_locals
    #         env_instance = None
            
    #         # Find the environment instance
    #         for var_name, var_value in calling_vars.items():
    #             if hasattr(var_value, 'data_debug_gfm_N'):
    #                 env_instance = var_value
    #                 break
            
    #         if env_instance:
    #             # Get variable names by comparing dataset objects
    #             dataset_names = []
    #             for dataset in datasets:
    #                 for var_name, var_value in vars(env_instance).items():
    #                     if id(var_value) == id(dataset):
    #                         dataset_names.append(var_name)
    #                         break
    #                 else:
    #                     dataset_names.append(f"dataset_{len(dataset_names)}")
    #         else:
    #             dataset_names = [f"dataset_{i}" for i in range(len(datasets))]
                
    #     finally:
    #         del frame
        
    #     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
    #     for dataset_idx, (data, name) in enumerate(zip(datasets, dataset_names)):
    #         headers = []
    #         if datamap:
    #             mapped_headers = []
    #             for key, value in datamap.items():
    #                 if key != 'time':
    #                     if isinstance(value, list):
    #                         for j, idx in enumerate(value):
    #                             mapped_headers.append((f"{key}[{j}]", idx))
    #                     else:
    #                         mapped_headers.append((key, value))
                
    #             mapped_headers.sort(key=lambda x: x[1])
    #             column_indices_mapped = set(idx for _, idx in mapped_headers)
    #             for i in range(data.shape[1]):
    #                 if i in column_indices_mapped:
    #                     header = next(name for name, idx in mapped_headers if idx == i)
    #                 else:
    #                     header = f"col_{i}"
    #                 headers.append(header)
    #         else:
    #             headers = [f"col_{i}" for i in range(data.shape[1])]
            
    #         if common_time is not None:
    #             csv_data = np.column_stack([common_time, data])
    #             headers.insert(0, 'time')
    #         else:
    #             csv_data = data
                
    #         filename = f"{self.save_folder}/{name}_{timestamp}.csv"
    #         np.savetxt(filename, csv_data, delimiter=',', header=','.join(headers), comments='')
    #         print(f"Saved {name} to: {filename}")

########################################################################
   

###########################################################################
    # def save_to_csv(self, datamap, datasets, common_time=None, dataset_names=None):
    #     """
    #     Save datasets to separate CSV files.
        
    #     Args:
    #         datamap: Dictionary mapping data names to column indices
    #         datasets: List of numpy arrays containing the data
    #         common_time: Optional common time array for all datasets
    #         dataset_names: Optional list of names for each dataset
    #     """
    #     if dataset_names is None:
    #         dataset_names = [f"dataset_{i}" for i in range(len(datasets))]
            
    #     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
    #     for dataset_idx, (data, name) in enumerate(zip(datasets, dataset_names)):
    #         # Create column headers
    #         headers = []
    #         data_columns = []
            
    #         # Add time column if available
    #         if common_time is not None:
    #             headers.append('time')
    #             data_columns.append(common_time)
    #         elif 'time' in datamap:
    #             headers.append('time')
    #             data_columns.append(data[:, datamap['time']])
                
    #         # Add data columns
    #         for key, value in datamap.items():
    #             if key != 'time':
    #                 if isinstance(value, list):
    #                     for j, idx in enumerate(value):
    #                         headers.append(f"{key}[{j}]")
    #                         data_columns.append(data[:, idx])
    #                 else:
    #                     headers.append(key)
    #                     data_columns.append(data[:, value])
            
    #         # Convert to numpy array and transpose for CSV format
    #         csv_data = np.column_stack(data_columns)
            
    #         # Generate filename
    #         filename = f"{self.save_folder}/{name}_{timestamp}.csv"
            
    #         # Save to CSV
    #         np.savetxt(filename, csv_data, delimiter=',', header=','.join(headers), comments='')
    #         print(f"Saved {name} to: {filename}")



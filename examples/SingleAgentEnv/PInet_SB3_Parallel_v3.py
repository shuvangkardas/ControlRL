import torch
import torch.nn as nn
from stable_baselines3.common.policies import ActorCriticPolicy
from torch.distributions import MultivariateNormal
from typing import Dict, List, Optional, Tuple
import numpy as np
from torch.distributions import Normal, Independent

# https://claude.ai/chat/ccef9cc8-480a-42ea-ab49-4b75ec11bc10


class SinglePIActorNetwork(nn.Module):
    def __init__(self, initial_weights: List[float]):
        super().__init__()
        self.Kp = nn.Parameter(torch.tensor(initial_weights[0], dtype=torch.float32))
        self.Ki = nn.Parameter(torch.tensor(initial_weights[1], dtype=torch.float32))
        self.wL_pu = 0.1810
        
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Get PI gains (ensure positive)
        Kp = abs(self.Kp)
        Ki = abs(self.Ki)
        
        # Extract state variables
        Vd = x[:, 4]
        Vq = x[:, 5]
        iLd = x[:, 6]
        iLq = x[:, 7]
        
        # Calculate PI control outputs
        Ud = Kp * x[:, 0] + Ki * x[:, 1]
        Uq = Kp * x[:, 2] + Ki * x[:, 3]
        
        # Add feedforward terms
        Ud += Vd - iLq * self.wL_pu
        Uq += Vq + iLd * self.wL_pu
        
        return torch.stack([Ud, Uq], dim=-1)


class ParallelPIActorNetwork(nn.Module):
    def __init__(self, num_agents: int, obs_dim_per_agent: int, initial_weights: List[List[float]]):
        super().__init__()
        self.num_agents = num_agents
        self.obs_dim_per_agent = obs_dim_per_agent
        
        # Create PI controllers for each agent with separate log_std
        self.pi_controllers = nn.ModuleList([
            SinglePIActorNetwork(initial_weights[i])
            for i in range(num_agents)
        ])
        
        # # Separate log_std for each agent
        self.log_stds = nn.ParameterList([
            nn.Parameter(torch.zeros(2))  # 2 actions per agent
            for _ in range(num_agents)
        ])

        # Try different initializations:
        # self.log_stds = nn.ParameterList([
        #     nn.Parameter(torch.zeros(2) - 0.5),  # Agent 0 starts with lower std
        #     nn.Parameter(torch.zeros(2))         # Agent 1 starts normal
        # ])
        
        # In ParallelPIActorNetwork __init__:
        # Initialize log_stds with negative values (since std = exp(log_std))
        # self.log_stds = nn.ParameterList([
        #     nn.Parameter(torch.ones(2) * -2.0)  # exp(-2) ≈ 0.135
        #     for _ in range(num_agents)
        # ])
    
    
    def forward(self, obs: torch.Tensor) -> Tuple[torch.Tensor, List[torch.Tensor]]:
        batch_size = obs.shape[0]
        actions_list = []
        stds_list = []
        
        for i in range(self.num_agents):
            start_idx = i * self.obs_dim_per_agent
            end_idx = (i + 1) * self.obs_dim_per_agent
            agent_obs = obs[:, start_idx:end_idx]
            
            # Get mean actions and std for this agent
            agent_actions = self.pi_controllers[i](agent_obs)
            agent_std = torch.exp(self.log_stds[i]).clamp(min=1e-3, max=10)
            
            actions_list.append(agent_actions)
            stds_list.append(agent_std)
        
        return torch.cat(actions_list, dim=-1), stds_list

class ParallelPICriticNetwork(nn.Module):
    def __init__(self, num_agents: int, obs_dim_per_agent: int, hidden_dims: List[int] = [64, 64]):
        super().__init__()
        self.num_agents = num_agents
        self.obs_dim_per_agent = obs_dim_per_agent
        
        # Single critic network that takes combined observations
        layers = []
        current_dim = obs_dim_per_agent * num_agents  # Combined observation dimension
        
        for hidden_dim in hidden_dims:
            layers.extend([
                nn.Linear(current_dim, hidden_dim),
                nn.ReLU()
            ])
            current_dim = hidden_dim
        
        # Output a single value
        layers.append(nn.Linear(current_dim, 1))
        self.network = nn.Sequential(*layers)
    
    def forward(self, obs: torch.Tensor) -> torch.Tensor:
        # Process entire observation at once
        return self.network(obs)

class ParallelPIActorCriticPolicy(ActorCriticPolicy):
    def __init__(
        self,
        observation_space,
        action_space,
        lr_schedule,
        num_agents: int = 2,
        initial_gains: Optional[List[List[float]]] = None,
        **kwargs
    ):
        super().__init__(
            observation_space,
            action_space,
            lr_schedule,
            **kwargs
        )
        
        # Configuration
        self.num_agents = num_agents
        self.obs_dim_per_agent = observation_space.shape[0] // num_agents
        self.action_dim_per_agent = action_space.shape[0] // num_agents
        
        if initial_gains is None:
            initial_gains = [[1.3, 12.8] for _ in range(num_agents)]
        
        # Initialize actor network
        self.pi_actor = ParallelPIActorNetwork(
            num_agents=num_agents,
            obs_dim_per_agent=self.obs_dim_per_agent,
            initial_weights=initial_gains
        )
        
        # Initialize critic network
        self.value_net = ParallelPICriticNetwork(
            num_agents=num_agents,
            obs_dim_per_agent=self.obs_dim_per_agent
        )
        
        # Create optimizer
        self.optimizer = self.optimizer_class(
            self.parameters(),
            lr=lr_schedule(1.0),
            **self.optimizer_kwargs
        )
    
    def forward(self, obs: torch.Tensor, deterministic: bool = False) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Forward pass in all the networks."""
        mean_actions, stds_list = self.pi_actor(obs)
        values = self.value_net(obs)
        
        if deterministic:
            actions = mean_actions
            log_prob = None
        else:
            # Sample actions for each agent
            actions_list = []
            log_probs = []
            
            for i in range(self.num_agents):
                start_idx = i * self.action_dim_per_agent
                end_idx = (i + 1) * self.action_dim_per_agent
                
                agent_mean = mean_actions[:, start_idx:end_idx]
                agent_std = stds_list[i]
                
                # Create distribution for this agent
                # covariance_matrix = torch.diag(agent_std.pow(2))
                # distribution = MultivariateNormal(agent_mean, covariance_matrix)

                distribution = Independent(Normal(agent_mean, agent_std), 1)

                
                # Sample action and get log prob
                agent_action = distribution.sample()
                actions_list.append(agent_action)
                log_probs.append(distribution.log_prob(agent_action))
            
            actions = torch.cat(actions_list, dim=-1)
            log_prob = torch.stack(log_probs, dim=-1).sum(dim=-1)
        
        return actions, values, log_prob
    
    def evaluate_actions(
        self, obs: torch.Tensor, actions: torch.Tensor
    ) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Evaluate actions with separate distributions for each agent."""
        mean_actions, stds_list = self.pi_actor(obs)
        values = self.value_net(obs)
        
        # Calculate log prob for each agent separately
        log_probs = []
        entropies = []
        
        for i in range(self.num_agents):
            start_idx = i * self.action_dim_per_agent
            end_idx = (i + 1) * self.action_dim_per_agent
            
            agent_mean = mean_actions[:, start_idx:end_idx]
            agent_actions = actions[:, start_idx:end_idx]
            agent_std = stds_list[i]
            
            # Create distribution for this agent
            covariance_matrix = torch.diag(agent_std.pow(2))
            distribution = MultivariateNormal(agent_mean, covariance_matrix)
            
            log_probs.append(distribution.log_prob(agent_actions))
            entropies.append(distribution.entropy())
        
        # Combine log probs and entropies
        combined_log_prob = torch.stack(log_probs, dim=-1).sum(dim=-1)
        combined_entropy = torch.stack(entropies, dim=-1).sum(dim=-1)
        
        return values, combined_log_prob, combined_entropy
    
    def predict_values(self, obs: torch.Tensor) -> torch.Tensor:
        """Predict values for given observations."""
        values = self.value_net(obs)
        return values
    
    def get_logging_data(self) -> dict:
        """Get PI controller parameters and distribution parameters for logging."""
        logging_data = {}
        
        with torch.no_grad():
            # Log parameters for each agent
            for i in range(self.num_agents):
                # Get PI parameters for this agent
                Kp = abs(self.pi_actor.pi_controllers[i].Kp.item())
                Ki = abs(self.pi_actor.pi_controllers[i].Ki.item())
                
                # Log individual agent parameters
                logging_data.update({
                    f"model/agent{i}/parameters/Kp": Kp,
                    f"model/agent{i}/parameters/Ki": Ki,
                    f"model/agent{i}/parameters/Ki_Kp_ratio": Ki/Kp,
                })
                
                # Get action distribution parameters
                log_std = self.pi_actor.log_stds[i].cpu().numpy()
                std = np.exp(log_std)
                logging_data.update({
                    f"model/agent{i}/distribution/std_d": std[0],
                    f"model/agent{i}/distribution/std_q": std[1]
                })
                
        return logging_data
"""
StarForge Environment Wrapper for PySC2

This module provides a Gym-compatible wrapper for PySC2 environments
with proper observation and action processing for the StarForge agent.
"""

import numpy as np
from typing import Dict, Tuple, Optional, Any
import gym
from gym import spaces
from pysc2.env import sc2_env
from pysc2.lib import features, actions

class StarForgeEnvWrapper(gym.Env):
    """Gym wrapper for PySC2 environments with StarForge-specific processing."""
    
    def __init__(
        self,
        map_name: str = "DefeatRoaches",
        screen_size: int = 64,
        minimap_size: int = 64,
        step_mul: int = 8,
        visualize: bool = False,
        max_episode_steps: int = 1000
    ):
        """
        Initialize the StarForge environment wrapper.
        
        Args:
            map_name: Name of the StarCraft II map
            screen_size: Size of screen feature layers
            minimap_size: Size of minimap feature layers
            step_mul: Game steps per agent step
            visualize: Whether to render the game
            max_episode_steps: Maximum steps per episode
        """
        super().__init__()
        
        self.map_name = map_name
        self.screen_size = screen_size
        self.minimap_size = minimap_size
        self.step_mul = step_mul
        self.visualize = visualize
        self.max_episode_steps = max_episode_steps
        
        # Create PySC2 environment
        self._create_pysc2_env()
        
        # Define observation and action spaces
        self.observation_space = self._define_observation_space()
        self.action_space = self._define_action_space()
        
        # State tracking
        self.current_step = 0
        self.prev_actions = np.zeros((10,), dtype=np.int32)  # Last 10 actions
        
    def _create_pysc2_env(self):
        """Create the underlying PySC2 environment."""
        self.pysc2_env = sc2_env.SC2Env(
            map_name=self.map_name,
            agent_interface_format=features.AgentInterfaceFormat(
                feature_dimensions=features.Dimensions(
                    screen=(self.screen_size, self.screen_size),
                    minimap=(self.minimap_size, self.minimap_size)
                ),
                use_feature_units=True,
                action_space=actions.ActionSpace.FEATURES,
            ),
            step_mul=self.step_mul,
            game_steps_per_episode=None,
            visualize=self.visualize
        )
        
    def _define_observation_space(self) -> spaces.Dict:
        """Define the observation space for StarForge."""
        # Screen features (height, width, channels)
        screen_shape = (self.screen_size, self.screen_size, 27)  # 27 feature layers
        
        # Minimap features
        minimap_shape = (self.minimap_size, self.minimap_size, 11)  # 11 feature layers
        
        # Player features (scalar values)
        player_features = 11
        
        # Previous actions (last 10 actions)
        prev_actions_shape = (10,)
        
        return spaces.Dict({
            'screen': spaces.Box(low=0, high=1, shape=screen_shape, dtype=np.float32),
            'minimap': spaces.Box(low=0, high=1, shape=minimap_shape, dtype=np.float32),
            'player': spaces.Box(low=0, high=1e6, shape=(player_features,), dtype=np.float32),
            'prev_actions': spaces.Box(low=0, high=1e6, shape=prev_actions_shape, dtype=np.int32),
            'available_actions': spaces.MultiBinary(len(actions.FUNCTIONS)),
        })
    
    def _define_action_space(self) -> spaces.Dict:
        """Define the hierarchical action space for StarForge."""
        # Hierarchical action space
        return spaces.Dict({
            # Level 1: Strategic decisions (build, tech, attack timing)
            'strategic': spaces.Discrete(10),  # 10 strategic options
            
            # Level 2: Tactical commands (unit grouping, positioning)
            'tactical': spaces.Discrete(8),  # 8 tactical options
            
            # Level 3: Micromanagement (individual unit actions)
            'micromanagement': spaces.Dict({
                'function_id': spaces.Discrete(len(actions.FUNCTIONS)),
                'screen_pos': spaces.Box(low=0, high=self.screen_size-1, shape=(2,), dtype=np.int32),
                'minimap_pos': spaces.Box(low=0, high=self.minimap_size-1, shape=(2,), dtype=np.int32),
                'queue': spaces.Discrete(2),  # 0=now, 1=queued
            })
        })
    
    def _process_observation(self, timestep) -> Dict[str, np.ndarray]:
        """Process PySC2 observation into StarForge format."""
        obs = timestep.observation
        
        # Process screen features
        screen_features = []
        for feature in obs.feature_screen:
            # Normalize to [0, 1]
            normalized = feature.astype(np.float32)
            if normalized.max() > 0:
                normalized /= normalized.max()
            screen_features.append(normalized)
        screen = np.stack(screen_features, axis=-1)
        
        # Process minimap features
        minimap_features = []
        for feature in obs.feature_minimap:
            normalized = feature.astype(np.float32)
            if normalized.max() > 0:
                normalized /= normalized.max()
            minimap_features.append(normalized)
        minimap = np.stack(minimap_features, axis=-1)
        
        # Process player features
        player = np.array([
            obs.player.minerals,
            obs.player.vespene,
            obs.player.food_used,
            obs.player.food_cap,
            obs.player.food_army,
            obs.player.food_workers,
            obs.player.idle_worker_count,
            obs.player.army_count,
            obs.player.warp_gate_count,
            obs.player.larva_count,
            obs.player.supply_used / max(obs.player.supply_cap, 1),
        ], dtype=np.float32)
        
        # Get available actions
        available_actions = np.zeros(len(actions.FUNCTIONS), dtype=np.int32)
        for action_id in obs.available_actions:
            if action_id < len(available_actions):
                available_actions[action_id] = 1
        
        return {
            'screen': screen,
            'minimap': minimap,
            'player': player,
            'prev_actions': self.prev_actions.copy(),
            'available_actions': available_actions,
        }
    
    def _convert_action(self, action: Dict) -> actions.FunctionCall:
        """Convert StarForge hierarchical action to PySC2 action."""
        # Extract action components
        strategic = action['strategic']
        tactical = action['tactical']
        micro = action['micromanagement']
        
        # For now, use micromanagement action directly
        # TODO: Implement proper hierarchical action conversion
        function_id = micro['function_id']
        screen_pos = tuple(micro['screen_pos'])
        minimap_pos = tuple(micro['minimap_pos'])
        queue = micro['queue']
        
        # Create PySC2 action
        if function_id == actions.FUNCTIONS.no_op.id:
            return actions.FunctionCall(function_id, [])
        elif function_id == actions.FUNCTIONS.move_screen.id:
            return actions.FunctionCall(function_id, [[0], screen_pos])
        elif function_id == actions.FUNCTIONS.attack_screen.id:
            return actions.FunctionCall(function_id, [[0], screen_pos])
        elif function_id == actions.FUNCTIONS.select_army.id:
            return actions.FunctionCall(function_id, [[0]])
        else:
            # Default to no-op for unimplemented actions
            return actions.FunctionCall(actions.FUNCTIONS.no_op.id, [])
    
    def reset(self) -> Dict[str, np.ndarray]:
        """Reset the environment."""
        self.current_step = 0
        self.prev_actions = np.zeros((10,), dtype=np.int32)
        
        timestep = self.pysc2_env.reset()[0]
        observation = self._process_observation(timestep)
        
        return observation
    
    def step(self, action: Dict) -> Tuple[Dict, float, bool, Dict]:
        """Take a step in the environment."""
        # Convert action to PySC2 format
        pysc2_action = self._convert_action(action)
        
        # Execute action
        timestep = self.pysc2_env.step([pysc2_action])[0]
        
        # Process observation
        observation = self._process_observation(timestep)
        
        # Get reward
        reward = timestep.reward
        
        # Check if done
        done = timestep.last() or (self.current_step >= self.max_episode_steps)
        
        # Update previous actions
        self.prev_actions = np.roll(self.prev_actions, 1)
        self.prev_actions[0] = action['micromanagement']['function_id']
        
        # Update step counter
        self.current_step += 1
        
        # Additional info
        info = {
            'timestep': timestep,
            'raw_reward': reward,
            'step': self.current_step,
        }
        
        return observation, reward, done, info
    
    def render(self, mode: str = 'human'):
        """Render the environment."""
        if self.visualize:
            # PySC2 handles visualization internally
            pass
        else:
            print(f"Step {self.current_step}: Environment running")
    
    def close(self):
        """Close the environment."""
        self.pysc2_env.close()
    
    def seed(self, seed: Optional[int] = None):
        """Set the random seed."""
        if seed is not None:
            np.random.seed(seed)
            # Note: PySC2 doesn't have direct seed control


class StarForgeEnvVec:
    """Vectorized environment for parallel training."""
    
    def __init__(self, num_envs: int = 8, **kwargs):
        """
        Initialize vectorized environment.
        
        Args:
            num_envs: Number of parallel environments
            **kwargs: Arguments passed to StarForgeEnvWrapper
        """
        self.num_envs = num_envs
        self.envs = [StarForgeEnvWrapper(**kwargs) for _ in range(num_envs)]
        
        # Single observation/action space (all envs are identical)
        self.observation_space = self.envs[0].observation_space
        self.action_space = self.envs[0].action_space
    
    def reset(self) -> list:
        """Reset all environments."""
        return [env.reset() for env in self.envs]
    
    def step(self, actions: list) -> Tuple[list, list, list, list]:
        """Step all environments."""
        observations, rewards, dones, infos = [], [], [], []
        
        for env, action in zip(self.envs, actions):
            obs, reward, done, info = env.step(action)
            observations.append(obs)
            rewards.append(reward)
            dones.append(done)
            infos.append(info)
        
        return observations, rewards, dones, infos
    
    def close(self):
        """Close all environments."""
        for env in self.envs:
            env.close()


# Factory function for easy environment creation
def make_starforge_env(
    map_name: str = "DefeatRoaches",
    screen_size: int = 64,
    minimap_size: int = 64,
    step_mul: int = 8,
    visualize: bool = False,
    max_episode_steps: int = 1000,
    num_envs: int = 1
) -> gym.Env:
    """
    Create a StarForge environment.
    
    Args:
        map_name: StarCraft II map name
        screen_size: Screen feature size
        minimap_size: Minimap feature size
        step_mul: Game steps per agent step
        visualize: Whether to render
        max_episode_steps: Max steps per episode
        num_envs: Number of parallel environments (1 for single, >1 for vectorized)
    
    Returns:
        Gym environment (single or vectorized)
    """
    if num_envs == 1:
        return StarForgeEnvWrapper(
            map_name=map_name,
            screen_size=screen_size,
            minimap_size=minimap_size,
            step_mul=step_mul,
            visualize=visualize,
            max_episode_steps=max_episode_steps
        )
    else:
        return StarForgeEnvVec(
            num_envs=num_envs,
            map_name=map_name,
            screen_size=screen_size,
            minimap_size=minimap_size,
            step_mul=step_mul,
            visualize=visualize,
            max_episode_steps=max_episode_steps
        )
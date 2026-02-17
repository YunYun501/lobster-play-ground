# StarForge: RL Strategy Design for StarCraft II

## Project Overview
**StarForge** is a reinforcement learning agent for StarCraft II that combines recent advances in model-based MARL, transformer architectures, and robust learning techniques.

## Design Philosophy
1. **Sample Efficiency**: Use model-based imagination to reduce environment interactions
2. **Strategic Depth**: Focus on both micromanagement and high-level decision-making
3. **Robustness**: Handle distribution shifts and environmental uncertainties
4. **Interpretability**: Provide tools for analyzing agent behavior and failures

## Architecture Design

### 1. State Representation
```
Input Layers:
├── Screen Features (RGB or feature layers)
├── Minimap Features
├── Non-spatial Player Data
└── Previous Actions (last K steps)

Encoder Architecture:
TransformerEncoder(
  layers=4,
  heads=8,
  dim=256,
  context_length=adaptive  # Based on Duan et al. (2025)
)
```

### 2. Action Space
**Hierarchical Action Design:**
- **Level 1**: Strategic decisions (build order, tech path, attack timing)
- **Level 2**: Tactical commands (unit grouping, positioning)
- **Level 3**: Micromanagement (individual unit actions)

**Action Sequencing:** Implement AOAD-MAT (Takayama & Fujita, 2025) for optimal action ordering.

### 3. Core Algorithm: Model-Based Robust MARL

```
Algorithm: StarForge-MB (Model-Based)
Components:
1. World Model (Variational Auto-Encoder)
   - Predicts next state given current state and action
   - Trained with reconstruction and prediction losses

2. State-Action Learned Embedding (SALE)
   - Joint representation of state and action spaces
   - Injected into imagination module and policy network

3. Robust Value Factorization (DrIGM)
   - Distributionally robust individual-global-maximum
   - Handles environmental uncertainties

4. Imagination Module
   - Rollouts from world model
   - Used for planning and data augmentation
```

### 4. Neural Network Architecture

```
StarForgeNetwork(
  encoder: TransformerEncoder,
  world_model: VAE,
  policy_head: AttentionPolicyNetwork,
  value_head: RobustValueNetwork,
  imagination: ImaginationModule
)
```

## Training Strategy

### Phase 1: Foundation Training
- **Environment**: PySC2 "DefeatRoaches" or similar micromanagement scenario
- **Algorithm**: PPO with model-based imagination
- **Steps**: 1M environment steps
- **Focus**: Basic unit control and coordination

### Phase 2: Strategic Training
- **Environment**: HLSMAC scenarios (Hong et al., 2025)
- **Algorithm**: K-level policy gradients (Reddi et al., 2025)
- **Steps**: Additional 2M steps
- **Focus**: High-level strategy and tactics

### Phase 3: Robustness Training
- **Environment**: Adversarial scenarios (SC2BA, Li et al., 2025)
- **Algorithm**: Distributionally robust MARL (Qu et al., 2026)
- **Focus**: Generalization and robustness

## Hyperparameter Configuration

### Model Parameters
```yaml
transformer:
  num_layers: 4
  num_heads: 8
  hidden_dim: 256
  dropout: 0.1
  
world_model:
  latent_dim: 128
  beta: 0.01  # VAE beta parameter
  imagination_steps: 5
  
policy:
  learning_rate: 3e-4
  entropy_coef: 0.01
  clip_param: 0.2
  
value:
  learning_rate: 1e-3
  clip_range: 0.2
  robust_alpha: 0.1  # Robustness parameter
```

### Training Parameters
```yaml
training:
  total_steps: 3_000_000
  batch_size: 32
  num_envs: 8
  rollout_length: 128
  
  checkpoint_freq: 100_000
  eval_freq: 10_000
  eval_episodes: 100
  
  use_imagination: true
  imagination_ratio: 0.3  # 30% imagined data
  
  curriculum:
    enabled: true
    difficulty_start: 0.1
    difficulty_end: 1.0
    schedule: linear
```

## Integration with PySC2

### Environment Wrapper
```python
class StarForgeEnvWrapper:
    def __init__(self, env):
        self.env = env
        self.observation_space = self._process_obs_space()
        self.action_space = self._process_action_space()
    
    def _process_obs_space(self):
        # Combine screen, minimap, and player features
        return DictSpace({
            'screen': BoxSpace(...),
            'minimap': BoxSpace(...),
            'player': BoxSpace(...),
            'prev_actions': BoxSpace(...)
        })
    
    def step(self, action):
        # Convert hierarchical action to PySC2 action
        sc2_action = self._action_converter(action)
        obs, reward, done, info = self.env.step(sc2_action)
        return self._process_obs(obs), reward, done, info
```

### Action Converter
- Maps hierarchical actions to PySC2 action interface
- Handles action sequencing and timing
- Validates action feasibility

## Evaluation Metrics

### Primary Metrics
1. **Win Rate**: Percentage of games won (100-episode average)
2. **Average Reward**: Normalized score per episode
3. **Sample Efficiency**: Learning curve vs environment steps

### Advanced Metrics (HLSMAC-inspired)
1. **Ability Utilization**: Effective use of unit abilities
2. **Advancement Efficiency**: Resource and tech progression
3. **Strategic Consistency**: Adherence to chosen strategy
4. **Robustness Score**: Performance under distribution shifts

### Interpretability Metrics
1. **Failure Attribution**: Identify root causes of losses
2. **Coordination Analysis**: Measure agent synchronization
3. **Decision Consistency**: Policy stability over time

## Implementation Plan

### Phase 1: Core Infrastructure (Week 1-2)
1. Set up PySC2 environment with custom wrapper
2. Implement transformer-based encoder
3. Create basic PPO implementation

### Phase 2: Model-Based Extensions (Week 3-4)
1. Implement world model (VAE)
2. Add imagination module
3. Integrate SALE embeddings

### Phase 3: Advanced Features (Week 5-6)
1. Implement robust value factorization (DrIGM)
2. Add action sequencing (AOAD-MAT)
3. Include K-level policy gradients

### Phase 4: Evaluation (Week 7-8)
1. Set up evaluation pipeline
2. Run experiments on multiple scenarios
3. Analyze results and iterate

## Expected Challenges & Mitigations

### Challenge 1: Computational Complexity
- **Mitigation**: Use mixed precision training, gradient accumulation
- **Mitigation**: Implement efficient attention mechanisms

### Challenge 2: Training Stability
- **Mitigation**: Use robust value factorization
- **Mitigation**: Implement gradient clipping and normalization

### Challenge 3: Strategic Complexity
- **Mitigation**: Curriculum learning from simple to complex scenarios
- **Mitigation**: Hierarchical action decomposition

### Challenge 4: Evaluation Diversity
- **Mitigation**: Test on multiple scenarios (micromanagement and strategic)
- **Mitigation**: Include adversarial evaluation (SC2BA)

## Success Criteria

### Minimum Viable Product
- Win rate > 60% on "DefeatRoaches" (baseline: built-in AI)
- Sample efficiency better than model-free baselines
- Code runs reproducibly with provided configuration

### Stretch Goals
- Win rate > 80% on HLSMAC scenarios
- Demonstrate robustness to environmental variations
- Provide interpretable failure analysis tools

## References
1. Wang & Meger (2026): Model-based MARL with SALE
2. Qu et al. (2026): Distributionally robust value factorization
3. Takayama & Fujita (2025): AOAD-MAT action sequencing
4. Hong et al. (2025): HLSMAC strategic benchmarks
5. Reddi et al. (2025): K-level policy gradients
6. Duan et al. (2025): Adaptive context length optimization
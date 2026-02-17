# StarForge Architecture Diagram

## System Overview
```
┌─────────────────────────────────────────────────────────────┐
│                    StarForge RL Agent                        │
├─────────────────────────────────────────────────────────────┤
│  Input Processing      │  Core Algorithm     │  Output       │
│  • Screen features     │  • Model-based MARL │  • Actions    │
│  • Minimap             │  • Transformer      │  • Value est  │
│  • Player data         │  • Robust learning  │  • Logits     │
│  • Previous actions    │  • Imagination      │               │
└─────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │  PySC2 Environment │
                    │  • StarCraft II    │
                    │  • Observations    │
                    │  • Rewards         │
                    └────────────────────┘
```

## Detailed Architecture

### 1. Input Processing Pipeline
```
PySC2 Observation
    │
    ├─── Screen Processor ───┐
    │   • CNN/Transformer    │
    │   • Feature extraction │
    │                        │
    ├─── Minimap Processor ──┤
    │   • CNN/Transformer    │
    │   • Spatial features   │
    │                        │
    └─── Player Data ────────┤
        • MLP                │
        • Non-spatial feats  │
                            │
                    Combined Representation
                    • Concatenation
                    • Layer normalization
```

### 2. Core Network Architecture
```
Combined Representation
          │
          ▼
┌─────────────────────────────┐
│   Transformer Encoder       │
│   • 4 layers, 8 heads       │
│   • Adaptive context length │
│   • Positional encoding     │
└─────────────┬───────────────┘
              │
    ┌─────────┴─────────┐
    ▼                   ▼
┌─────────┐       ┌─────────┐
│ World   │       │ Policy  │
│ Model   │       │ Head    │
│ (VAE)   │       │         │
└────┬────┘       └────┬────┘
     │                 │
     ▼                 ▼
┌─────────┐       ┌─────────┐
│Imagination│     │ Action  │
│Module    │     │ Logits  │
│(Rollouts)│     │         │
└─────────┘       └─────────┘
```

### 3. Training Loop
```
┌─────────────────────────────────────┐
│         Training Iteration          │
├─────────────────────────────────────┤
│ 1. Collect trajectories (env steps) │
│ 2. Update world model (VAE)         │
│ 3. Generate imagined rollouts       │
│ 4. Compute advantages (GAE)         │
│ 5. Update policy (PPO)              │
│ 6. Update value function (DrIGM)    │
│ 7. Log metrics & checkpoint         │
└─────────────────────────────────────┘
```

### 4. Action Execution Pipeline
```
Policy Output (Action Logits)
          │
          ▼
┌─────────────────────────────┐
│   Action Sequencer          │
│   (AOAD-MAT)                │
│   • Determine action order  │
│   • Validate feasibility    │
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│   Action Converter          │
│   • Hierarchical → PySC2    │
│   • Timing coordination     │
└─────────────┬───────────────┘
              │
              ▼
         PySC2 Environment
```

## Component Specifications

### Transformer Encoder
- **Type**: Pre-norm transformer
- **Layers**: 4
- **Heads**: 8
- **Hidden dim**: 256
- **FFN dim**: 1024
- **Dropout**: 0.1
- **Activation**: GELU

### World Model (VAE)
- **Encoder**: 3-layer MLP
- **Decoder**: 3-layer MLP
- **Latent dim**: 128
- **Beta**: 0.01 (β-VAE)
- **Loss**: Reconstruction + KL divergence

### Policy Head
- **Architecture**: MLP with attention
- **Layers**: 2
- **Hidden dim**: 256
- **Output**: Action logits (hierarchical)

### Value Head (DrIGM)
- **Architecture**: Robust value factorization
- **Base**: QMIX-style mixing network
- **Robustness**: Distributionally robust formulation
- **Output**: State value + individual values

### Imagination Module
- **Rollout length**: 5 steps
- **Planning**: Monte Carlo tree search (lightweight)
- **Usage**: 30% of training data

## Data Flow

### Forward Pass
```
Observation → Encoder → Hidden State
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
               World Model          Policy Head
                    │                   │
                    ▼                   ▼
               Next State Pred    Action Logits
                    │                   │
                    └─────────┬─────────┘
                              ▼
                        Value Estimate
```

### Training Flow
```
Real Data →│→ Policy Update
           │→ World Model Update
           │
Imagined Data →│→ Policy Update (auxiliary)
               │→ Value Function Update
```

## Memory and Computation

### GPU Memory Estimate
- **Batch size**: 32
- **Sequence length**: 128
- **Model params**: ~15M
- **GPU memory**: ~4GB (training), ~2GB (inference)

### Training Time Estimate
- **Environment steps**: 3M
- **Steps/sec**: ~100 (8 parallel envs)
- **Total time**: ~8 hours (GPU)
- **Checkpoints**: Every 100K steps

## Integration Points

### With PySC2
- **Observation**: `pysc2.lib.features` compatible
- **Actions**: `pysc2.lib.actions` conversion
- **Rewards**: Custom reward shaping wrapper

### With ML Libraries
- **Deep Learning**: PyTorch
- **RL Algorithms**: Custom implementation (PPO, etc.)
- **Logging**: TensorBoard, WandB optional

### With Evaluation
- **Metrics**: Custom evaluation pipeline
- **Benchmarks**: SMAC, HLSMAC, SC2BA
- **Visualization**: Replay analysis tools
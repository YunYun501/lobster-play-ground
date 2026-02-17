# Literature Review

## Executive Summary
This literature review covers recent reinforcement learning papers (2024-2026) focused on StarCraft II and real-time strategy games. The research identifies key trends in multi-agent RL, including model-based approaches, transformer architectures, robustness techniques, and strategic decision-making frameworks.

## Papers Summary

### Recent Trends (2024-2026)
1. **Model-Based MARL**: Increased use of world models and imagination for sample efficiency
2. **Transformer Architectures**: Attention mechanisms for handling long-term dependencies
3. **Robustness Methods**: Distributionally robust learning for sim-to-real transfer
4. **Strategic Focus**: Shift from micromanagement to high-level tactical decision-making
5. **Interpretability**: Tools for analyzing failure modes and coordination breakdowns

### Key Papers
See detailed summaries in `research/papers/summaries/2025_2026_starcraft_rl_summary.md`

## Methodology Analysis

### State Representation
- **Current approaches**: Screen features, minimap, non-spatial player data
- **Emerging trends**: Joint state-action embeddings, temporal context optimization
- **Recommendation**: Use transformer-based encoders with adaptive context length

### Action Space Design
- **Standard**: PySC2 discrete action space
- **Innovations**: Hierarchical actions, action sequencing considerations
- **Recommendation**: Implement action ordering as in AOAD-MAT (2025)

### Learning Algorithms
- **Popular**: PPO, IMPALA, QMIX variants
- **Recent advances**: Model-based extensions, distributionally robust formulations
- **Recommendation**: Combine model-based imagination with robust value factorization

### Training Paradigms
- **Common**: Centralized training with decentralized execution (CTDE)
- **Advanced**: Self-play, league training, curriculum learning
- **Recommendation**: Use K-level policy gradients for improved coordination

## Implementation Insights

### Code Availability
Several papers provide open-source implementations:
- SC2Tools (2025): Dataset API and tooling
- APyMARL (2025): Adversarial benchmarking library
- DrIGM (2026): Robust value factorization code

### Performance Metrics
Beyond win rate, consider:
- Ability utilization (HLSMAC, 2025)
- Advancement efficiency
- Sample efficiency
- Robustness to distribution shifts

## Gaps and Opportunities

### Research Gaps
1. Limited work on resource management and economy in RL
2. Few papers address full-game StarCraft (beyond micromanagement)
3. Limited exploration of heterogeneous agent teams

### Project Opportunities
1. Implement recent model-based approaches
2. Focus on strategic decision-making
3. Include robustness and interpretability features
4. Benchmark against HLSMAC scenarios


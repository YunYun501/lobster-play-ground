# Reinforcement Learning Papers Collection

## Overview
This collection includes peer-reviewed reinforcement learning papers from arXiv and other academic sources. All papers are freely available for academic use.

## Downloaded Papers (in `rl_papers/` folder)

### 1. **Playing Atari with Deep Reinforcement Learning** (2013)
- **Authors**: Volodymyr Mnih, Koray Kavukcuoglu, David Silver, et al.
- **Significance**: First paper to demonstrate deep neural networks learning control policies from raw video data
- **File**: `Playing_Atari_with_Deep_Reinforcement_Learning.pdf`
- **URL**: https://arxiv.org/pdf/1312.5602.pdf

### 2. **Trust Region Policy Optimization** (2015)
- **Authors**: John Schulman, Sergey Levine, Philipp Moritz, Michael I. Jordan, Pieter Abbeel
- **Significance**: Introduces TRPO, a policy optimization method with monotonic improvement guarantees
- **File**: `Trust_Region_Policy_Optimization.pdf`
- **URL**: https://arxiv.org/pdf/1502.05477.pdf

### 3. **Proximal Policy Optimization Algorithms** (2017)
- **Authors**: John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, Oleg Klimov
- **Significance**: PPO algorithm family with clipped objective for stable policy updates
- **File**: `Proximal_Policy_Optimization_Algorithms.pdf`
- **URL**: https://arxiv.org/pdf/1707.06347.pdf

### 4. **Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor** (2018)
- **Authors**: Tuomas Haarnoja, Aurick Zhou, Pieter Abbeel, Sergey Levine
- **Significance**: SAC algorithm combining off-policy learning with maximum entropy framework
- **File**: `Soft_Actor_Critic.pdf`
- **URL**: https://arxiv.org/pdf/1801.01290.pdf

### 5. **Deep Reinforcement Learning with Double Q-learning** (2015)
- **Authors**: Hado van Hasselt, Arthur Guez, David Silver
- **Significance**: Addresses overestimation bias in Q-learning with Double DQN
- **File**: `Deep_Reinforcement_Learning_Double_Q_learning.pdf`
- **URL**: https://arxiv.org/pdf/1509.06461.pdf

## Additional Important RL Papers (Not Downloaded)

### 6. **Human-level control through deep reinforcement learning** (Nature, 2015)
- **Authors**: Volodymyr Mnih et al.
- **Significance**: DQN achieving human-level performance on Atari games
- **URL**: https://www.nature.com/articles/nature14236.pdf
- **Note**: Requires institutional access or use arXiv version

### 7. **Asynchronous Methods for Deep Reinforcement Learning** (2016)
- **Authors**: Volodymyr Mnih, Adria Puigdomenech Badia, Mehdi Mirza, et al.
- **Significance**: A3C algorithm for parallel RL training
- **URL**: https://arxiv.org/pdf/1602.01783.pdf

### 8. **Rainbow: Combining Improvements in Deep Reinforcement Learning** (2017)
- **Authors**: Matteo Hessel, Joseph Modayil, Hado van Hasselt, et al.
- **Significance**: Combines 7 improvements to DQN for state-of-the-art performance
- **URL**: https://arxiv.org/pdf/1710.02298.pdf

## How to Access More Papers

### arXiv Search Queries:
1. **General RL**: `reinforcement learning`
2. **Deep RL**: `deep reinforcement learning`
3. **Multi-agent RL**: `multi-agent reinforcement learning`
4. **Offline RL**: `offline reinforcement learning`
5. **Meta RL**: `meta reinforcement learning`

### Academic Databases:
1. **arXiv**: https://arxiv.org/
2. **Google Scholar**: https://scholar.google.com/
3. **Papers with Code**: https://paperswithcode.com/
4. **OpenReview**: https://openreview.net/

### Top RL Conferences:
1. **ICML** (International Conference on Machine Learning)
2. **NeurIPS** (Neural Information Processing Systems)
3. **ICLR** (International Conference on Learning Representations)
4. **AAAI** (Association for the Advancement of Artificial Intelligence)
5. **IJCAI** (International Joint Conference on Artificial Intelligence)

## Usage Notes

1. **Academic Use**: These papers are for academic research and educational purposes
2. **Citation**: Always cite the original authors when using their work
3. **Copyright**: Respect copyright laws and terms of use
4. **Updates**: RL field evolves rapidly - check for newer versions and citations

## Quick Download Commands

```bash
# Download individual papers
wget https://arxiv.org/pdf/1312.5602.pdf -O Playing_Atari.pdf
wget https://arxiv.org/pdf/1502.05477.pdf -O TRPO.pdf
wget https://arxiv.org/pdf/1707.06347.pdf -O PPO.pdf

# Or use curl
curl -O https://arxiv.org/pdf/1801.01290.pdf
```

## Learning Path Recommendation

For beginners in RL:
1. Start with **Playing Atari with Deep Reinforcement Learning** (DQN basics)
2. Read **Deep Reinforcement Learning with Double Q-learning** (improvements to DQN)
3. Study **Proximal Policy Optimization Algorithms** (modern policy gradient methods)
4. Explore **Soft Actor-Critic** (state-of-the-art model-free RL)

For advanced researchers:
1. Review **Trust Region Policy Optimization** (theoretical foundations)
2. Explore recent arXiv papers for cutting-edge research
3. Check conference proceedings (ICML, NeurIPS, ICLR)

---
*Last updated: February 2026*  
*All papers are from peer-reviewed sources (arXiv, Nature, etc.)*
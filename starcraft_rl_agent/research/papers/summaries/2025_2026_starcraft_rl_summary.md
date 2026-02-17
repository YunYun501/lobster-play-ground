# StarCraft RL Papers Summary (2025-2026)

## Key Papers Identified

### 1. "Multi-Agent Model-Based Reinforcement Learning with Joint State-Action Learned Embeddings" (2026)
- **Authors**: Zhizun Wang, David Meger
- **Venue**: arXiv, 2026
- **Core Methodology**: Model-based MARL framework with joint state-action representation learning using variational auto-encoders. Introduces State-Action Learned Embedding (SALE) injected into imagination module and joint agent network.
- **Key Results**: Improved long-term planning and optimization under limited real-environment interactions.
- **Relevance**: Directly tested on StarCraft II Micro-Management, shows promise for sample-efficient learning.
- **Implementation Insights**: Combines world models with value factorization methods.

### 2. "Distributionally Robust Cooperative Multi-Agent Reinforcement Learning via Robust Value Factorization" (2026)
- **Authors**: Chengrui Qu et al.
- **Venue**: ICLR 2026
- **Core Methodology**: Introduces Distributionally robust IGM (DrIGM) principle for robust value factorization against environmental uncertainties.
- **Key Results**: Improved out-of-distribution performance on StarCraft environments.
- **Relevance**: Addresses sim-to-real gap and system noise - critical for practical deployment.
- **Implementation Insights**: Compatible with existing value-factorization architectures (VDN/QMIX/QTRAN).

### 3. "Interpretable Failure Analysis in Multi-Agent Reinforcement Learning Systems" (2026)
- **Authors**: Risal Shahriar Shefin et al.
- **Core Methodology**: Two-stage gradient-based framework for interpretable failure detection and attribution in MARL systems.
- **Key Results**: 88.2-99.4% Patient-0 detection accuracy in StarCraft II environments.
- **Relevance**: Provides tools for diagnosing cascading failures - important for robust agent development.
- **Implementation Insights**: Uses Taylor-remainder analysis and geometric analysis of critic derivatives.

### 4. "StarCraft+: Benchmarking Multi-agent Algorithms in Adversary Paradigm" (2025)
- **Authors**: Yadong Li et al.
- **Core Methodology**: Creates StarCraft II battle arena (SC2BA) for algorithm-vs-algorithm evaluation with fairness and customizability.
- **Key Results**: New benchmark for MARL algorithms in adversarial settings.
- **Relevance**: Provides more diverse and versatile evaluation environment than fixed AI opponents.
- **Implementation Insights**: Includes APyMARL library with easy-to-use interfaces.

### 5. "Adaptive Context Length Optimization with Low-Frequency Truncation for Multi-Agent Reinforcement Learning" (2025)
- **Authors**: Wenchang Duan et al.
- **Core Methodology**: Dynamic context length optimization via temporal gradient analysis with Fourier-based low-frequency truncation.
- **Key Results**: State-of-the-art performance on SMACv2 and other benchmarks.
- **Relevance**: Addresses long-term dependencies and non-Markovian environments in StarCraft.
- **Implementation Insights**: Efficient input representation filtering redundant information.

### 6. "AOAD-MAT: Transformer-based multi-agent deep reinforcement learning model considering agents' order of action decisions" (2025)
- **Authors**: Shota Takayama, Katsuhide Fujita
- **Venue**: PRIMA 2025
- **Core Methodology**: Transformer-based MARL that explicitly considers order of agent action decisions.
- **Key Results**: Outperforms existing MAT and baseline models on StarCraft benchmarks.
- **Relevance**: Shows importance of action sequencing in cooperative MARL.
- **Implementation Insights**: Integrates action order prediction into PPO-based loss function.

### 7. "HLSMAC: A New StarCraft Multi-Agent Challenge for High-Level Strategic Decision-Making" (2025)
- **Authors**: Xingxing Hong et al.
- **Core Methodology**: New benchmark with 12 scenarios based on classical stratagems from Thirty-Six Stratagems.
- **Key Results**: Evaluates high-level strategic decision-making beyond micromanagement.
- **Relevance**: Focuses on tactical maneuvering, timing coordination, and deception.
- **Implementation Insights**: Includes novel metrics beyond win rate (ability utilization, advancement efficiency).

## Emerging Trends (2024-2026)

### 1. **Model-Based Approaches**
- Increasing use of world models and imagination for sample efficiency
- Joint state-action representations for better coordination

### 2. **Robustness and Reliability**
- Distributionally robust methods for sim-to-real transfer
- Interpretable failure analysis and debugging tools

### 3. **Transformer Architectures**
- Transformer-based policies for handling long-term dependencies
- Attention mechanisms for agent coordination

### 4. **Strategic Decision-Making**
- Shift from micromanagement to high-level strategy
- Benchmarks focusing on tactical and strategic elements

### 5. **Algorithmic Improvements**
- Dynamic context length optimization
- Consideration of action sequencing
- K-level policy gradients for better coordination

## Recommendations for Our Project

1. **Architecture**: Consider transformer-based model with joint state-action embeddings
2. **Training**: Use model-based approach with imagination for sample efficiency
3. **Robustness**: Implement distributionally robust value factorization
4. **Evaluation**: Test on both micromanagement and strategic scenarios
5. **Analysis**: Include interpretable failure analysis tools

## Key Citations for Implementation
- Wang & Meger (2026): Model-based MARL with SALE
- Qu et al. (2026): DrIGM for robust value factorization
- Takayama & Fujita (2025): AOAD-MAT for action sequencing
- Hong et al. (2025): HLSMAC for strategic evaluation
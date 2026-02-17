# Research Summary: RL Papers for SSE Trading (2023-2026)

## Overview
This document summarizes recent reinforcement learning papers (2023-2026) applied to Shanghai Stock Exchange (SSE) A-share trading and Chinese financial markets. The focus is on extracting actionable insights for developing a profitable RL trading agent.

## Key Papers Identified

### 1. **The Enhanced Physics-Informed Kolmogorov-Arnold Networks: Applications of Newton's Laws in Financial Deep Reinforcement Learning (RL) Algorithms** (2026)
- **Authors**: Trang Thoi, Hung Tran, Tram Thoi, Huaiyang Zhong
- **Year**: 2026
- **Venue**: arXiv
- **Key Algorithm**: Physics-Informed Kolmogorov-Arnold Networks (PIKANs) integrated with DRL
- **State Representation**: Multi-dimensional financial time series data
- **Reward Function**: Sharpe ratio-based with physics-informed regularization
- **Results on Chinese Data**: Evaluated across China, Vietnam, and US markets. PIKAN-based agents delivered higher cumulative/annualized returns, superior Sharpe/Calmar ratios, and better drawdown characteristics compared to standard DRL baselines.
- **Strengths**: 
  - Parameter-efficient and interpretable function approximation using learnable B-spline univariate functions
  - Physics-informed regularization promotes second-order temporal consistency
  - Particularly effective in highly dynamic and noisy financial markets
- **Limitations**: Requires careful tuning of physics regularization parameters
- **Relevance**: High - Directly addresses Chinese market optimization with novel network architecture

### 2. **Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market** (2025)
- **Authors**: Chujun He et al.
- **Year**: 2025
- **Venue**: arXiv
- **Key Algorithm**: Multi-agent RL with hierarchical architecture
- **State Representation**: 
  - Macro indicators
  - Industry-level information
  - Firm-specific fundamental, technical, report, and news data
- **Reward Function**: Risk-adjusted returns with drawdown control
- **Results on Chinese Data**: Consistently outperforms standard benchmarks and state-of-the-art multi-agent trading systems on CSI 300 Index constituents.
- **Architecture**:
  1. Macro agent: Dynamic sector screening based on economic indicators
  2. Four firm-level agents: Fundamental, Technical, Report, News
  3. Portfolio agent: RL-based policy for trading strategy
  4. Risk Control agent: Position adjustment based on market volatility
- **Strengths**: Hierarchical design linking top-down macro screening with bottom-up fundamental analysis
- **Relevance**: Very high - Specifically designed for China's A-share market with comprehensive multi-agent approach

### 3. **Learning from Expert Factors: Trajectory-level Reward Shaping for Formulaic Alpha Mining** (2025)
- **Authors**: Junjie Zhao et al.
- **Year**: 2025
- **Venue**: arXiv
- **Key Algorithm**: RL with Trajectory-level Reward Shaping (TLRS)
- **State Representation**: Symbolic expression space for alpha factor generation
- **Reward Function**: Dense intermediate rewards based on subsequence-level similarity to expert formulas
- **Results on Chinese Data**: Tested on six major Chinese and US stock indices. TLRS improves Rank Information Coefficient by 9.29% over existing methods.
- **Strengths**: 
  - Reduces training variance with reward centering mechanism
  - Constant time complexity with respect to feature dimension (vs linear for baselines)
  - Enables efficient exploration of symbolic search space
- **Relevance**: High - Focuses on interpretable alpha factor mining for Chinese markets

### 4. **A Deep Reinforcement Learning Framework for Dynamic Portfolio Optimization: Evidence from China's Stock Market** (2024)
- **Authors**: Gang Huang, Xiaohua Zhou, Qingyang Song
- **Year**: 2024
- **Venue**: arXiv
- **Key Algorithm**: Actor-Critic DRL with novel Sharpe ratio reward function
- **State Representation**: Multi-dimensional financial time series processed through image-based deep neural networks
- **Reward Function**: Average Sharpe ratio engineered for stable convergence
- **Results on Chinese Data**: Validated on CSI 300 Index constituents. Superior performance in portfolio allocation and risk mitigation.
- **Innovations**:
  1. Novel Sharpe ratio reward function for Actor-Critic algorithms
  2. Integration of random sampling strategies during training
  3. Image-based DNN architectures for financial time series
- **Relevance**: High - Specifically tested on Chinese market with practical trading considerations

### 5. **Deep Reinforcement Learning for Long-Short Portfolio Optimization** (2020, updated 2025)
- **Authors**: Gang Huang, Xiaohua Zhou, Qingyang Song
- **Year**: 2020 (updated 2025)
- **Venue**: arXiv
- **Key Algorithm**: DRL with comprehensive short-selling mechanisms
- **State Representation**: Multi-dimensional financial time series
- **Reward Function**: Mean Sharpe ratio
- **Results on Chinese Data**: Achieves consistent positive returns during backtesting with superior risk-adjusted returns and reduced maximum drawdown.
- **Key Innovations**:
  1. Comprehensive short-selling mechanism accounting for dynamic transaction evolution
  2. Long-short optimization framework
  3. Strategic avoidance of underperforming assets
- **Relevance**: Medium - Older paper but updated with relevant insights for Chinese market

## Common Themes and Insights

### 1. **Algorithm Preferences**
- **Actor-Critic methods** dominate recent research (PPO, DDPG, SAC)
- **Multi-agent systems** showing promise for complex financial tasks
- **Hierarchical RL** effective for combining macro and micro analysis
- **Physics-informed regularization** emerging as stability enhancement

### 2. **State Representation Trends**
- Multi-dimensional time series (price, volume, technical indicators)
- Macroeconomic indicators for Chinese market context
- Fundamental data integration (financial reports, news sentiment)
- Image-based representations for pattern recognition

### 3. **Reward Function Design**
- Sharpe ratio variants most common
- Risk-adjusted returns with drawdown penalties
- Trajectory-level shaping for dense rewards
- Physics-informed regularization for temporal consistency

### 4. **Chinese Market Specific Adaptations**
- **CSI 300 Index** as common test universe
- **T+1 settlement** consideration in some implementations
- **Retail dominance** and policy impacts addressed in multi-agent designs
- **Market microstructure** considerations for order execution

### 5. **Risk Management Approaches**
- Dynamic position sizing based on volatility
- Sector diversification constraints
- Stop-loss mechanisms
- Maximum drawdown limits

## Recommended Approaches for SSE Trading Agent

Based on the research, the most promising directions are:

1. **Multi-Agent Hierarchical Architecture** (from Paper #2)
   - Separate agents for macro analysis, stock selection, and risk control
   - Enables specialization and parallel processing

2. **Physics-Informed Regularization** (from Paper #1)
   - Improves training stability in noisy markets
   - Promotes temporal consistency in decisions

3. **Trajectory-Level Reward Shaping** (from Paper #3)
   - Addresses sparse reward problem in financial RL
   - Enables more efficient exploration

4. **Comprehensive Short-Selling Mechanism** (from Paper #5)
   - Important for risk management in volatile markets
   - Enables hedging strategies

## Data Requirements for Implementation

1. **Primary Data Sources**:
   - Tushare API for SSE A-share data (OHLCV, fundamentals)
   - Chinese macroeconomic indicators (CPI, PMI, interest rates)
   - Sector indices and industry classifications

2. **Time Period**: 2015-2023 for comprehensive regime coverage
   - 2015-2020: Training
   - 2021-2023: Testing

3. **Universe**: SSE 50 Index constituents (tickers: 600, 601, 603, 605)

## Next Steps for Strategy Architect

1. Design hierarchical multi-agent architecture
2. Incorporate physics-informed regularization
3. Implement trajectory-level reward shaping
4. Add comprehensive risk management with short-selling
5. Ensure SSE-specific adaptations (T+1, price limits, commissions)

## References

1. Thoi, T., Tran, H., Thoi, T., & Zhong, H. (2026). The Enhanced Physics-Informed Kolmogorov-Arnold Networks: Applications of Newton's Laws in Financial Deep Reinforcement Learning (RL) Algorithms. arXiv:2602.01388.

2. He, C., Huang, Z., Li, X., et al. (2025). Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market. arXiv:2510.21147.

3. Zhao, J., Zhang, C., Wang, C., & Yang, P. (2025). Learning from Expert Factors: Trajectory-level Reward Shaping for Formulaic Alpha Mining. arXiv:2507.20263.

4. Huang, G., Zhou, X., & Song, Q. (2024). A Deep Reinforcement Learning Framework for Dynamic Portfolio Optimization: Evidence from China's Stock Market. arXiv:2412.18563.

5. Huang, G., Zhou, X., & Song, Q. (2020/2025). Deep Reinforcement Learning for Long-Short Portfolio Optimization. arXiv:2012.13773.
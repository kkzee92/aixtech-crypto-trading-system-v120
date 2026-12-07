# Trading Strategies (v120)

## Multi-Factor Adaptive Framework
Each asset class receives a weighted combination of:
- RSI (relative strength)
- Bollinger %B (mean-reversion / breakout)
- MACD histogram (momentum)
- Short vs long EMA trend filter
- Adaptive threshold scaled by recent realized volatility

### Asset-Class Weights (illustrative)
| Asset Class | RSI | BB | MACD | Threshold Multiplier |
|-------------|-----|----|------|----------------------|
| major       | 0.40|0.30| 0.30 | 1.0                  |
| mid_alt     | 0.40|0.30| 0.30 | 1.0                  |
| small_alt / high_vol | 0.45 | 0.35 | 0.20 | 1.2          |
| stable      | 0.30|0.50| 0.20 | 0.7                  |
| perp        | 0.35|0.30| 0.35 | 1.0                  |
| defi        | 0.40|0.30| 0.30 | 1.0                  |

Signals are generated only when the composite score exceeds an adaptive threshold. All outputs are paper signals only.

## Risk Gates
- Volatility-scaled position sizing stubs
- Anomaly veto (residual, autocorrelation, entropy)
- Rate limiter on generation
- Audit of every demo run

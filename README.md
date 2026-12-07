# AIxTech Crypto Trading System v120

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (RSI, MACD, Bollinger Bands, ADX-style proxies, adaptive volatility thresholds, multi-horizon confirmation, volume/liquidity weighting), advanced anomaly detection, and strengthened zero-trust cyber and data security architecture. Research and educational purposes only.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Builds on previous versions (v11–v119) and AI coding-agent harness patterns from zeekiankok92. v120 enhancements include:

- Refined asset-class strategies with RSI, MACD histogram, Bollinger %B, ADX-like trend strength, adaptive signal thresholds based on recent volatility, multi-horizon EMA confirmation, volume profile and liquidity proxies, Hurst-inspired persistence factors
- Advanced risk gates with multi-stat, residual, correlation, autocorrelation, entropy, and spectral anomaly vetoes
- Strengthened zero-trust security: expanded secret redaction (API keys, tokens, private keys), HMAC-signed Merkle audit logs, adaptive token-bucket rate limiting, input validation, and circuit-breaker stubs
- Synthetic data mode by default for CI and safe agent development
- CI gates (tests, basic security checks)

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class mid_alt
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class high_vol
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT

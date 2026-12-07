# Cyber and Data Security Architecture (v120 Zero-Trust)

## Threat Model
- API key or credential leakage
- Data exfiltration of signals, positions, or strategies
- Market data manipulation or anomalous regimes
- Strategy reverse engineering
- Supply-chain / dependency risks
- Insider or process-level privilege escalation

## Security Layers

### 1. Identity & Access
- No hard-coded secrets. Environment or encrypted vault only.
- Scoped, short-lived credentials (read-only for research).
- Principle of least privilege per module.

### 2. Data Protection
- Redaction of secrets in all logs and outputs.
- HMAC-signed audit entries.
- Merkle tree integrity for the audit log.
- No plaintext sensitive data persisted beyond necessity.

### 3. Runtime Protection
- Adaptive token-bucket rate limiting.
- Multi-stat anomaly detection (volatility, residual, autocorrelation, entropy, spectral proxies).
- Circuit-breaker stubs on extreme scores or data quality failures.
- Strict input validation on synthetic and external feeds.

### 4. Monitoring & Response
- Immutable append-only audit log with hash chaining.
- Merkle root for integrity verification.
- Alerting stubs on rate-limit hits or anomaly vetoes.

### 5. Secure Development
- Paper-only by default.
- CI includes basic secret scanning and unit tests.
- Dependency pinning recommended.

## Asset Class Considerations
- **Major / Large-alt**: Balanced multi-factor (RSI + BB + MACD).
- **Mid / Small / High-vol**: Higher RSI/BB weight, wider adaptive thresholds.
- **Stable**: Tighter thresholds, mean-reversion bias.
- **Perp**: Funding-aware proxies, moderate leverage awareness in sizing (paper only).
- **DeFi**: Liquidity and on-chain proxy weighting.

All strategies remain paper-only. No live execution path is implemented.

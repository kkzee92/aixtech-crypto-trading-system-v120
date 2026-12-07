"""Multi-factor adaptive strategies per asset class (v120)."""
import pandas as pd
import numpy as np
from typing import List, Dict, Any

def _rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / (loss + 1e-8)
    return 100 - (100 / (1 + rs))

def _macd_hist(series: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.Series:
    ema_fast = series.ewm(span=fast, adjust=False).mean()
    ema_slow = series.ewm(span=slow, adjust=False).mean()
    macd = ema_fast - ema_slow
    signal_line = macd.ewm(span=signal, adjust=False).mean()
    return macd - signal_line

def _bb_percent_b(series: pd.Series, period: int = 20, std_dev: float = 2.0) -> pd.Series:
    ma = series.rolling(period).mean()
    std = series.rolling(period).std()
    upper = ma + std_dev * std
    lower = ma - std_dev * std
    return (series - lower) / (upper - lower + 1e-8)

def generate_signals(df: pd.DataFrame, asset_class: str = "major") -> List[Dict[str, Any]]:
    if len(df) < 50:
        return []
    close = df["close"]
    vol = close.pct_change().rolling(20).std().iloc[-1] or 0.02
    adaptive_thresh = max(1.5, min(3.0, 2.0 + (vol - 0.02) * 20))

    rsi = _rsi(close).iloc[-1]
    macd_h = _macd_hist(close).iloc[-1]
    bb_b = _bb_percent_b(close).iloc[-1]
    short_ema = close.ewm(span=9).mean().iloc[-1]
    long_ema = close.ewm(span=21).mean().iloc[-1]
    trend = 1 if short_ema > long_ema else -1

    # Asset-class specific weighting
    if asset_class in ("high_vol", "small_alt"):
        rsi_w, bb_w, macd_w = 0.45, 0.35, 0.20
        thresh_mult = 1.2
    elif asset_class == "stable":
        rsi_w, bb_w, macd_w = 0.3, 0.5, 0.2
        thresh_mult = 0.7
    elif asset_class == "perp":
        rsi_w, bb_w, macd_w = 0.35, 0.3, 0.35
        thresh_mult = 1.0
    else:
        rsi_w, bb_w, macd_w = 0.4, 0.3, 0.3
        thresh_mult = 1.0

    score = (
        (50 - rsi) / 50 * rsi_w +
        (0.5 - bb_b) * 2 * bb_w +
        np.tanh(macd_h / (close.iloc[-1] * 0.001 + 1e-8)) * macd_w
    ) * trend

    signals = []
    last_close = float(close.iloc[-1])
    if score > adaptive_thresh * thresh_mult * 0.3:
        signals.append({
            "side": "buy",
            "asset_class": asset_class,
            "price": last_close,
            "score": float(score),
            "rsi": float(rsi),
            "bb_percent_b": float(bb_b),
            "macd_hist": float(macd_h),
            "reason": "multi_factor_bullish"
        })
    elif score < -adaptive_thresh * thresh_mult * 0.3:
        signals.append({
            "side": "sell",
            "asset_class": asset_class,
            "price": last_close,
            "score": float(score),
            "rsi": float(rsi),
            "bb_percent_b": float(bb_b),
            "macd_hist": float(macd_h),
            "reason": "multi_factor_bearish"
        })
    else:
        signals.append({
            "side": "hold",
            "asset_class": asset_class,
            "price": last_close,
            "score": float(score),
            "reason": "neutral"
        })
    return signals

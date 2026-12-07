"""Zero-trust security utilities for paper-only system (v120)."""
import hashlib
import hmac
import json
import re
from datetime import datetime
from typing import Any, Dict, List, Optional
import time

class RateLimiter:
    def __init__(self, capacity: int = 20, refill_rate: float = 0.5):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.last_refill = time.time()

    def allow(self) -> bool:
        now = time.time()
        self.tokens = min(self.capacity, self.tokens + (now - self.last_refill) * self.refill_rate)
        self.last_refill = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

def redact_secrets(text: str) -> str:
    patterns = [
        r'(sk-[a-zA-Z0-9_-]{20,})',
        r'(xai-[a-zA-Z0-9_-]{20,})',
        r'(api[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{10,})',
        r'(secret[=:]\s*["\']?)([a-zA-Z0-9_-]{8,})',
        r'(private[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{20,})',
    ]
    result = text
    for pat in patterns:
        result = re.sub(pat, r'\1***REDACTED***', result, flags=re.IGNORECASE)
    return result

class AuditLog:
    def __init__(self, hmac_key: Optional[bytes] = None):
        self.entries: List[Dict[str, Any]] = []
        self.hmac_key = hmac_key or b"demo-research-key-v120"

    def log(self, event: Dict[str, Any]) -> str:
        entry = {
            "ts": datetime.utcnow().isoformat() + "Z",
            "event": event,
            "prev_hash": self._last_hash() or "genesis"
        }
        payload = json.dumps(entry, sort_keys=True, default=str).encode()
        entry["hash"] = hashlib.sha256(payload).hexdigest()
        entry["hmac"] = hmac.new(self.hmac_key, payload, hashlib.sha256).hexdigest()
        self.entries.append(entry)
        return entry["hash"]

    def _last_hash(self) -> Optional[str]:
        return self.entries[-1]["hash"] if self.entries else None

    def merkle_root(self) -> str:
        if not self.entries:
            return "empty"
        hashes = [e["hash"] for e in self.entries]
        while len(hashes) > 1:
            if len(hashes) % 2 == 1:
                hashes.append(hashes[-1])
            hashes = [hashlib.sha256((hashes[i] + hashes[i+1]).encode()).hexdigest()
                      for i in range(0, len(hashes), 2)]
        return hashes[0]

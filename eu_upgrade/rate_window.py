"""Per-key sliding-window rate limiter for API mesh gateways."""
from collections import defaultdict, deque


class SlidingWindowLimiter:
    def __init__(self, limit, window_seconds):
        if limit <= 0 or window_seconds <= 0:
            raise ValueError("limit and window_seconds must be positive")
        self.limit = limit
        self.window = window_seconds
        self._hits = defaultdict(deque)

    def _trim(self, key, now):
        q = self._hits[key]
        while q and q[0] <= now - self.window:
            q.popleft()
        return q

    def allow(self, key, now):
        q = self._trim(key, now)
        if len(q) >= self.limit:
            return False
        q.append(now)
        return True

    def remaining(self, key, now):
        return self.limit - len(self._trim(key, now))

import time


class Timer:
    def __init__(self, minutes: int):
        if minutes <= 0:
            raise ValueError("minutes must be > 0")
        self.total = minutes * 60
        self.remaining = self.total
        self._running = False

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        start = time.time()
        # Use sub-second tracking but update integer seconds; avoid drift.
        carry = 0.0
        while self._running and self.remaining > 0:
            time.sleep(0.1)
            now = time.time()
            delta = now - start
            start = now
            carry += delta
            whole = int(carry)
            if whole:
                self.remaining = max(0, self.remaining - whole)
                carry -= whole

    def pause(self) -> None:
        self._running = False

    def resume(self) -> None:
        self.start()

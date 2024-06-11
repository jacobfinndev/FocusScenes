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
        while self._running and self.remaining > 0:
            time.sleep(0.1)
            now = time.time()
            self.remaining -= int(now - start)
            start = now

    def pause(self) -> None:
        self._running = False

    def resume(self) -> None:
        self.start()


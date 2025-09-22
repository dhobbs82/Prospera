# src/audio_manager.py
import os, random
from pathlib import Path

class AudioManager:
    def __init__(self, sounds_dir: Path):
        self.disabled = bool(int(os.getenv("AUDIO_DISABLED", "0")))
        self.ok = False
        self.sounds_dir = Path(sounds_dir)
        self._bank = {}

        if self.disabled:
            return

        try:
            import pygame
            self.pg = pygame
            pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
            pygame.mixer.init()
            self.ok = True
        except Exception:
            self.ok = False

    def available(self):
        return self.ok and not self.disabled

    def load_variants(self, key: str, filenames: list[str], volume: float = 1.0):
        if not self.available(): return
        arr = []
        for fn in filenames:
            path = self.sounds_dir / fn
            if path.exists():
                s = self.pg.mixer.Sound(path.as_posix())
                s.set_volume(volume)
                arr.append(s)
        if arr:
            self._bank[key] = arr

    def play(self, key: str):
        if not self.available(): return
        arr = self._bank.get(key)
        if arr:
            random.choice(arr).play()

    def quit(self):
        if self.available():
            self.pg.mixer.quit()

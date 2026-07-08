import pygame
from pathlib import Path

class Sound:
    def __init__(self):
        pygame.mixer.init()
        sound_path = Path(__file__).resolve().parent.parent / "assets" / "videoplayback.wav"
        self.sound = pygame.mixer.Sound(str(sound_path))
        self.playing = False

    def beep(self):
        if not self.playing:
            self.sound.play(-1)
            self.playing = True

    def stop(self):
        if self.playing:
            self.sound.stop()
            self.playing = False

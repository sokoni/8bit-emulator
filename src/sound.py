import pygame

class Sound:
    def __init__(self):
        pygame.mixer.init()
        self.sound = pygame.mixer.Sound("assets/beep.wav")

    def beep(self):
        self.sound.play()

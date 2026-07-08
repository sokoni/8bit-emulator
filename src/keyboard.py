import pygame

KEY_MAP = {
    pygame.K_1: 0x1, pygame.K_2: 0x2, pygame.K_3: 0x3, pygame.K_4: 0xC,
    pygame.K_q: 0x4, pygame.K_w: 0x5, pygame.K_e: 0x6, pygame.K_r: 0xD,
    pygame.K_a: 0x7, pygame.K_s: 0x8, pygame.K_d: 0x9, pygame.K_f: 0xE,
    pygame.K_z: 0xA, pygame.K_x: 0x0, pygame.K_c: 0xB, pygame.K_v: 0xF,
}

class Keyboard:
    def __init__(self):
        self.keys = [0] * 16

    def update(self):
        pressed = pygame.key.get_pressed()
        for key, value in KEY_MAP.items():
            self.keys[value] = 1 if pressed[key] else 0

    def is_key_pressed(self, key_code):
        if key_code < 0 or key_code >= len(self.keys):
            return False
        return self.keys[key_code] == 1

    def wait_for_key(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key in KEY_MAP:
                        return KEY_MAP[event.key]
            pygame.time.wait(10)

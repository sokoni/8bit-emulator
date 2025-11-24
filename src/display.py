import pygame

class Display:
    def __init__(self, scale=15):
        self.width = 64
        self.height = 32
        self.scale = scale
        self.screen = pygame.display.set_mode((self.width * scale, self.height * scale))

        self.gfx = [[0] * self.width for _ in range(self.height)]

    def clear(self):
        self.gfx = [[0] * self.width for _ in range(self.height)]
        pygame.display.flip()

    def draw(self, x, y, I, n, memory):
        collision = 0

        for row in range(n):
            sprite = memory[I + row]

            for col in range(8):
                if sprite & (0x80 >> col):
                    px = (x + col) % 64
                    py = (y + row) % 32

                    if self.gfx[py][px] == 1:
                        collision = 1

                    self.gfx[py][px] ^= 1

        self.render()
        return collision

    def render(self):
        for y in range(self.height):
            for x in range(self.width):
                color = (255, 255, 255) if self.gfx[y][x] else (0, 0, 0)
                pygame.draw.rect(self.screen, color,
                                 (x * self.scale, y * self.scale, self.scale, self.scale))
        pygame.display.flip()

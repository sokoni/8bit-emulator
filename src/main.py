import pygame
from cpu import Chip8CPU
from display import Display
from keyboard import Keyboard
from sound import Sound
from menu import list_roms
from debugger import Debugger

def main():
    pygame.init()

    display = Display()
    keyboard = Keyboard()
    sound = Sound()

    cpu = Chip8CPU(display, keyboard, sound)
    debugger = Debugger(cpu)

    rom_path = list_roms()
    cpu.load_rom(rom_path)

    clock = pygame.time.Clock()
    timer_accumulator = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    debugger.print_state()

        keyboard.update()
        cpu.step()
        timer_accumulator += clock.tick(600)
        while timer_accumulator >= 1000 / 60:
            cpu.tick_timers()
            timer_accumulator -= 1000 / 60

if __name__ == "__main__":
    main()

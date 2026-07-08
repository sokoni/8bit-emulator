import random

class Chip8CPU:
    def __init__(self, display, keyboard, sound):
        self.display = display
        self.keyboard = keyboard
        self.sound = sound

        self.memory = [0] * 4096
        self.V = [0] * 16
        self.I = 0
        self.pc = 0x200
        self.stack = []
        self.delay_timer = 0
        self.sound_timer = 0
        self.draw_flag = False

        # Load fontset
        self.fontset = [
            0xF0, 0x90, 0x90, 0x90, 0xF0,
            0x20, 0x60, 0x20, 0x20, 0x70,
            0xF0, 0x10, 0xF0, 0x80, 0xF0,
            0xF0, 0x10, 0xF0, 0x10, 0xF0,
            0x90, 0x90, 0xF0, 0x10, 0x10,
            0xF0, 0x80, 0xF0, 0x10, 0xF0,
            0xF0, 0x80, 0xF0, 0x90, 0xF0,
            0xF0, 0x10, 0x20, 0x40, 0x40,
            0xF0, 0x90, 0xF0, 0x90, 0xF0,
            0xF0, 0x90, 0xF0, 0x10, 0xF0,
            0xF0, 0x90, 0xF0, 0x90, 0x90,
            0xE0, 0x90, 0xE0, 0x90, 0xE0,
            0xF0, 0x80, 0x80, 0x80, 0xF0,
            0xE0, 0x90, 0x90, 0x90, 0xE0,
            0xF0, 0x80, 0xF0, 0x80, 0xF0,
            0xF0, 0x80, 0xF0, 0x80, 0x80
        ]
        for i in range(len(self.fontset)):
            self.memory[i] = self.fontset[i]

    def load_rom(self, rom_path):
        with open(rom_path, "rb") as f:
            rom = f.read()

        if len(rom) > len(self.memory) - 0x200:
            raise ValueError("ROM is too large to fit in CHIP-8 memory")

        for index, byte in enumerate(rom):
            self.memory[0x200 + index] = byte

    # Main step cycle
    def step(self):
        opcode = (self.memory[self.pc] << 8) | self.memory[self.pc + 1]
        self.pc += 2
        self.execute(opcode)

    def tick_timers(self):
        if self.delay_timer > 0:
            self.delay_timer -= 1

        if self.sound_timer > 0:
            self.sound.beep()
            self.sound_timer -= 1
            if self.sound_timer == 0:
                self.sound.stop()

    # Opcode execution
    def execute(self, opcode):
        nnn = opcode & 0x0FFF
        kk  = opcode & 0x00FF
        n   = opcode & 0x000F
        x   = (opcode & 0x0F00) >> 8
        y   = (opcode & 0x00F0) >> 4

        match opcode & 0xF000:
            case 0x0000:
                if kk == 0xE0:  
                    self.display.clear()
                elif kk == 0xEE:
                    self.pc = self.stack.pop()
            case 0x1000:
                self.pc = nnn
            case 0x2000:
                self.stack.append(self.pc)
                self.pc = nnn
            case 0x3000:
                if self.V[x] == kk: self.pc += 2
            case 0x4000:
                if self.V[x] != kk: self.pc += 2
            case 0x5000:
                if self.V[x] == self.V[y]: self.pc += 2
            case 0x6000:
                self.V[x] = kk
            case 0x7000:
                self.V[x] = (self.V[x] + kk) & 0xFF
            case 0x8000:
                match n:
                    case 0x0: self.V[x] = self.V[y]
                    case 0x1: self.V[x] |= self.V[y]
                    case 0x2: self.V[x] &= self.V[y]
                    case 0x3: self.V[x] ^= self.V[y]
                    case 0x4:
                        total = self.V[x] + self.V[y]
                        self.V[0xF] = 1 if total > 255 else 0
                        self.V[x] = total & 0xFF
                    case 0x5:
                        self.V[0xF] = 1 if self.V[x] >= self.V[y] else 0
                        self.V[x] = (self.V[x] - self.V[y]) & 0xFF
                    case 0x6:
                        self.V[0xF] = self.V[x] & 1
                        self.V[x] >>= 1
                    case 0x7:
                        self.V[0xF] = 1 if self.V[y] >= self.V[x] else 0
                        self.V[x] = (self.V[y] - self.V[x]) & 0xFF
                    case 0xE:
                        self.V[0xF] = (self.V[x] >> 7) & 1
                        self.V[x] = (self.V[x] << 1) & 0xFF
            case 0x9000:
                if self.V[x] != self.V[y]: self.pc += 2
            case 0xA000:
                self.I = nnn
            case 0xB000:
                self.pc = nnn + self.V[0]
            case 0xC000:
                self.V[x] = random.randint(0, 255) & kk
            case 0xD000:
                self.V[0xF] = self.display.draw(self.V[x], self.V[y], self.I, n, self.memory)
            case 0xE000:
                match kk:
                    case 0x9E:
                        if self.keyboard.is_key_pressed(self.V[x]): self.pc += 2
                    case 0xA1:
                        if not self.keyboard.is_key_pressed(self.V[x]): self.pc += 2
            case 0xF000:
                match kk:
                    case 0x07: self.V[x] = self.delay_timer
                    case 0x15: self.delay_timer = self.V[x]
                    case 0x18: self.sound_timer = self.V[x]
                    case 0x1E: self.I = (self.I + self.V[x]) & 0xFFF
                    case 0x0A: self.V[x] = self.keyboard.wait_for_key()
                    case 0x29: self.I = self.V[x] * 5
                    case 0x33:
                        self.memory[self.I] = self.V[x] // 100
                        self.memory[self.I+1] = (self.V[x] // 10) % 10
                        self.memory[self.I+2] = self.V[x] % 10
                    case 0x55:
                        for i in range(x+1): self.memory[self.I + i] = self.V[i]
                    case 0x65:
                        for i in range(x+1): self.V[i] = self.memory[self.I + i]

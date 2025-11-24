class Debugger:
    def __init__(self, cpu):
        self.cpu = cpu

    def print_state(self):
        print("\n=== CPU STATE ===")
        print(f"PC: {hex(self.cpu.pc)}   I: {hex(self.cpu.I)}")
        print("Registers:")
        for i in range(16):
            print(f"V{i:X}: {hex(self.cpu.V[i])}", end="  ")
        print("\nDelay:", self.cpu.delay_timer, " Sound:", self.cpu.sound_timer)

    def print_memory(self, start=0x200, end=0x300):
        print("\n=== MEMORY ===")
        for i in range(start, end, 16):
            chunk = " ".join(f"{self.cpu.memory[x]:02X}" for x in range(i, i+16))
            print(hex(i), chunk)

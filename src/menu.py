import os

def list_roms(rom_folder="roms"):
    files = [f for f in os.listdir(rom_folder) if f.endswith(".ch8")]
    for i, rom in enumerate(files):
        print(f"{i+1}) {rom}")
    choice = int(input("\nSelect ROM number: ")) - 1
    return os.path.join(rom_folder, files[choice])

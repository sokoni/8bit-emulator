from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def list_roms(rom_folder=None):
    rom_path = Path(rom_folder) if rom_folder else PROJECT_ROOT / "roms"

    if not rom_path.exists():
        raise FileNotFoundError(f"ROM folder not found: {rom_path}")

    files = sorted(path for path in rom_path.iterdir() if path.suffix.lower() == ".ch8")
    if not files:
        raise FileNotFoundError(f"No .ch8 ROM files found in {rom_path}")

    for i, rom in enumerate(files, start=1):
        print(f"{i}) {rom.name}")

    while True:
        try:
            choice = int(input("\nSelect ROM number: "))
        except ValueError:
            print("Please enter a number from the list.")
            continue

        if 1 <= choice <= len(files):
            return str(files[choice - 1])

        print(f"Please choose a number between 1 and {len(files)}.")

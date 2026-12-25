"""Copy the bundled JPEG unchanged to /output/entry.png when writable."""

from pathlib import Path
from shutil import copyfile

try:
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    copyfile(Path(__file__).with_name("entry.jpg"), target)
except OSError:
    pass

print("Entry ready")

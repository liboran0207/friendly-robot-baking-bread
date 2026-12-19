import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "friendly-robot-baking-bread-1024.png")

def main():
    with open(SRC, "rb") as f:
        header = f.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", header[16:24])
    size = os.path.getsize(SRC)
    print(f"image: {width}x{height}, {size} bytes")
    assert (width, height) == (1024, 1024)
    assert size <= 1024 * 1024
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, "/output/entry.png")
    print("wrote /output/entry.png")

if __name__ == "__main__":
    main()

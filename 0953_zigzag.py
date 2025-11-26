import time
import os
import ascii_magic
import sys
import msvcrt
from datetime import datetime

IMAGE_PATH = "kucing.jpg"
MAX_INDENT = 30
SPEED = 0.05


ascii_art = ascii_magic.AsciiArt.from_image(IMAGE_PATH)
ascii_text = ascii_art.to_ascii(columns=60)

indent = 0
increasing = True
direction = 1   


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def save_result(ascii_data, indent_value, direction_value):
    filename = "output_zigzag.txt"
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "w", encoding="utf-8") as f:

        f.write(f"Saved at: {now}\n")
        f.write("\n=== ASCII Art ===\n")
        f.write(ascii_data)

    print(f"\nHasil zigzag telah disimpan ke: {filename}")


try:
    while True:
        clear()

        for line in ascii_text.split("\n"):
            print(" " * indent + line)

        if msvcrt.kbhit():
            key = msvcrt.getch().decode().lower()
            if key == "a":
                direction = -1
            elif key == "d":
                direction = 1

        time.sleep(SPEED)

        if increasing:
            indent += 1 * direction
            if indent >= MAX_INDENT:
                increasing = False
            if indent <= 0:
                increasing = False
        else:
            indent -= 1 * direction
            if indent <= 0:
                increasing = True
            if indent >= MAX_INDENT:
                increasing = True

except KeyboardInterrupt:
    save_result(ascii_text, indent, direction)
    sys.exit()

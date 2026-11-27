"""One Word for Your Wi-Fi: write a single word to /output/entry.txt.

The word names the ten seconds of staring at the router's blinking lights
while it reboots -- the wait every home Wi-Fi user knows by heart.
"""
import os

WORD = "tenseconds"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)

if __name__ == "__main__":
    main()

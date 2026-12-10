#!/usr/bin/env python3
"""joyboy-wifi-1: one line of comedy about Wi-Fi passwords, <= 140 chars."""
import os

TEXT = "Our Wi-Fi password is 'incorrect': now, when guests ask for it, I just say 'the password is incorrect' — and I'm never lying."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()

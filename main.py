"""The toaster explains the burnt breakfast.
The entry is the toaster's excuse, kept under 160 characters.
"""

import os

LINE = "I didn't burn it. I gave your bread a tan so it could finally feel confident next to the coffee."


def main():
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

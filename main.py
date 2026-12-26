"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself Miso sleeps on my pillow by accident, then at 6:18 "
    "she stretches into the warm dent and looks at me like the tenant "
    "has changed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

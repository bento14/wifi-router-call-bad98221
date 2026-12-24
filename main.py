"""Write the one-line entry for u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221 to /output/entry.txt."""
import os

ENTRY = "Your voice arrived 300ms before your lips moved, so I dropped the call to restore causality."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

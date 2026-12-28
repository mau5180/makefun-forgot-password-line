"""Forgot Your Password Again: The One-Line Excuse - entry.

Prints the entry (130 characters).
"""

ENTRY = 'I changed it to something unforgettable after the last lockout, which worked perfectly: I have forgotten it with total confidence.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

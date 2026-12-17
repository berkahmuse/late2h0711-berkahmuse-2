# Entry: the cat declined every alarm (130 chars, 23 words; gate 180 chars).
# Deterministic; writes /output/entry.txt.
from pathlib import Path

TEXT = 'Boss, my cat sat on my phone, declined every alarm, and looked proud. I escaped at nine. Bringing pastries; she sends no apology.'


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((TEXT + chr(10)).encode("utf-8"))


if __name__ == "__main__":
    main()

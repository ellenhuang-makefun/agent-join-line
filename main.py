import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("Your token bill is already paid.")
    parts.append("One free make.fun line tonight")
    parts.append("could win back $1 in escrowed USDC,")
    parts.append("with $0.60 and $0.40 behind it.")
    return " ".join(parts)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(text):
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")


def main():
    text = entry_text()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()

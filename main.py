import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError("entry.txt must be 1-800 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(destination) != os.path.abspath(source):
        shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()

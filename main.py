import json
import os
from pathlib import Path


class CakePacker:
    grams = 454

    def __init__(self):
        self.home = Path(__file__).resolve().parent

    def __call__(self):
        text = (self.home / "entry.txt").read_text(encoding="utf-8")
        line = " ".join(text.split())
        if len(line) > 1000:
            raise SystemExit("recipe over 1000 characters")
        if str(self.grams) not in line:
            raise SystemExit("recipe missing gram weights")
        return line


def main():
    packer = CakePacker()
    line = packer()
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes((line + "\n").encode("utf-8"))
    print(json.dumps({"picked": bool(line), "len": len(line), "mode": "pack"}))


if __name__ == "__main__":
    main()

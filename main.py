"""Entry for make.fun: Lock the Character, Lock the Look."""

import os

ENTRY = (
    "LOCK: [NAME], [AGE], [FACE: shape/eyes/brows], [HAIR: color/style], "
    "[OUTFIT: exact colors], [SIGNATURE PROP], [ART STYLE], [PALETTE]. Repeat "
    "this block verbatim in every scene prompt; change only [ACTION], [SETTING], "
    "[CAMERA]. Never redesign face, hair, outfit, or prop. Example: Milo, 8, "
    "round face, amber eyes, messy teal hair, mustard hoodie, red scarf, paper "
    "plane, soft 2D storybook, warm pastel palette."
)


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 1000
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

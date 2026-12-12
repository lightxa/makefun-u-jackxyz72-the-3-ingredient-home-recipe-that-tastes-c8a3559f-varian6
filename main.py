"""One line, three cheap ingredients: chicken thighs, oranges, soy.

The trick is a cold dry pan: the skin renders its own fat and crisps
like glass, then the pan juices reduce with orange and soy into a
dark, glossy lacquer that tastes like a bistro sauce.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160

ENTRY = (
    "Crisp 4 chicken thighs skin-down in a cold dry pan 12 min, "
    "flip 2 min; reduce pan juices with 2 oranges' juice + "
    "2 tbsp soy to lacquer: glossy, bistro-dark."
)


def validate(entry: str) -> str:
    """Enforce the kit gate: one non blank line of 1 to 160 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

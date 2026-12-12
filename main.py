"""Emit a single validated recipe line to the harness output path."""

from dataclasses import dataclass
from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160


@dataclass(frozen=True)
class RecipeCard:
    """A recipe assembled from ordered text fragments."""

    fragments: tuple[str, ...]

    @property
    def line(self) -> str:
        return "".join(self.fragments).strip()


CARD = RecipeCard(
    fragments=(
        "Crisp 4 chicken thighs skin-down in a cold dry pan 12 min, ",
        "flip 2 min; reduce pan juices with 2 oranges' juice + 2 tbsp soy ",
        "to lacquer: glossy, bistro-dark.",
    )
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the contract."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(line)} outside {MIN_LENGTH}..{MAX_LENGTH}"
        )
    return line


def emit(card: RecipeCard, destination: Path = OUTPUT_PATH) -> str:
    text = validate(card.line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return text


def main() -> None:
    print(emit(CARD))


if __name__ == "__main__":
    main()

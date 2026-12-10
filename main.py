"""Write the house excuse for a printer that fails at the worst moment."""

from pathlib import Path

EXCUSE = (
    "It's not broken, it's allergic to consequences "
    "\u2014 it printed fine until this page had a deadline."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

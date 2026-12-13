"""One-line excuse entry.

Writes the excuse to /output/entry.txt when the grader provides that
directory, and falls back to a local entry.txt for a manual run.
"""

from pathlib import Path

EXCUSE = (
    "I gave hello world a 400-line config: one line says hello, "
    "the other 399 are witnesses who saw nothing."
)


def output_path() -> Path:
    graded = Path("/output")
    if graded.is_dir():
        return graded / "entry.txt"
    return Path(__file__).with_name("entry.txt")


def main() -> None:
    target = output_path()
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()

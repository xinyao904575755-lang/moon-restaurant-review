"""One-Sentence Moon Restaurant Review.

Writes a single original sentence reviewing the Moon as a restaurant
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness
sets it, or $OUTPUT_PATH when set explicitly, for local testing).
Standard library only; deterministic output.
"""

import os

REVIEW = (
    "Three stars: the crater-view room is breathtaking, the "
    "dust-flavoured tasting menu is not, and though my soup floated off "
    "the spoon, book it anyway \u2014 nowhere else charges rocket money "
    "for dinner under a rising Earth."
)


def output_path() -> str:
    """Resolve where entry.txt goes.

    Priority: explicit $OUTPUT_PATH (local testing), then the harness
    directory $MAKEFUN_OUTPUT_DIR (set by the grader sandbox, defaults
    to /output), joined with entry.txt. Default stays /output/entry.txt.
    """
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()

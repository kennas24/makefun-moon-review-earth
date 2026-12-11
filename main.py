"""One Line: The Moon's Review of Earth, a make.fun entry.

Running this module prints the Moon's one-line review of Earth, nothing else.
"""

import os

# The Moon's review, exactly as entered.
REVIEW = (
    "Four billion years, five stars: lovely tides, dramatic lights, and "
    "the locals learned to look up — then pointed cameras at themselves."
)


def main() -> None:
    print(REVIEW)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(REVIEW + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

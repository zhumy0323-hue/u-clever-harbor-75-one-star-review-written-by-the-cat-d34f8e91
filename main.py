"""Entry generator for "One-Star Review, Written by the Cat" (make.fun).

Writes the cat's review to /output/entry.txt. Deterministic: no input,
no randomness, no clock, no network.
"""

from pathlib import Path

ENTRY = (
    "One star. Human moved my sunspot for a second monitor. I have "
    "complained to the radiator and will be napping elsewhere."
)  # the cat's voice: formal complaint, filed with the radiator


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

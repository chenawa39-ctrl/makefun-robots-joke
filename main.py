"""Write one single-line joke about robots taking over everyday life."""

import os

JOKE = (
    "My kettle gives me a pep talk while it boils every morning, and it's now "
    "the only appliance in the house that still believes in me — "
    "the toaster gave up months ago."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    assert 1 <= len(text) <= 240, f"joke length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "joke must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

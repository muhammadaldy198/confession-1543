"""Write one fridge dating-profile line to /output/entry.txt.

The fridge hears his confession: he waters the herbs,
apologizes to the spinach, and still orders fries at
11:58 p.m. Split self, specific receipt, time lands last.
Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "Confession: he waters the herbs, apologizes to the "
    "spinach, and still orders fries at 11:58 p.m."
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text and text == text.strip()
    assert len(text.encode("utf-8")) == len(text)
    assert text.endswith("p.m.")
    assert text.startswith("Confession:")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

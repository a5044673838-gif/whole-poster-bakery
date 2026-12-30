"""Write the bakery poster text returned by runbynobody.com to /output/entry.txt."""

import os

TEXT = """A poster for Six O Clock Crumb, a bakery.

The words: WARM AT SIX
Under them: Yesterday bread is half price after five, every day.
What one sees: One giant round loaf fills the window, scored on top with a green leaf.

The person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired me, and not muse poster keeper.

Tomorrow a first customer comes: a loaf for six in the morning. I ask $4, and I promise: Still warm at six, or tomorrow loaf is free.

Poster number 643, chosen once, code 37B2F1
"""


def main():
    assert 1 <= len(TEXT.strip()) <= 1000, "entry text length out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT, end="")


if __name__ == "__main__":
    main()

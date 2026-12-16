"""Write the One Formula, Same Face entry to /output/entry.txt."""
import os

# The formula is built from short pieces so the file stays easy to read.
PARTS = [
    "LOCK (paste verbatim every time):",
    "'Mara, 34, oval face, one dimple left cheek,",
    "dark bob with a silver streak at the left temple,",
    "amber eyes, small scar through right eyebrow;",
    "style: warm 35mm film still, soft grain;",
    "light: golden window light from camera-left, teal shadows.'",
    "TEMPLATE: [LOCK] + [scene/action]",
    "+ [shot: close-up/medium/wide, 50mm]",
    "+ 'same face, same hair, same light direction;",
    "negative: different person, new hairstyle, harsh flash, cartoon.'",
    "SCENES: 1) Mara laughs in a rainy market, holding oranges.",
    "2) Mara reads on a night train, window light on her left cheek.",
    "3) Mara blows out birthday candles, silver streak catching the glow.",
    "CHECKLIST: dimple+scar present? streak on same side?",
    "light still from left? palette amber/teal?",
    "If any fails, regenerate with the LOCK block first, scene second.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 1000, "entry must be 1 to 1000 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()

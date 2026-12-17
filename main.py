import os

TEXT = (
    "1. Off heat, don't stir. Spoon fluffy top rice into a bowl, "
    "leaving scorched bottom plus a thin pale buffer.\n"
    "2. Spread gently, uncovered 2 min, so smoky steam escapes "
    "and grains stay separate.\n"
    "3. Cover with a clean dry towel under the lid 5 min to trap "
    "burnt odor; fluff lightly."
)


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "I signed a treaty with my pillow: it keeps the drool, I keep the alarm "
    "— then it annexed my whole cheek and I slept through both."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

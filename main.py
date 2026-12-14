import os

TEXT = 'My alarm rang at seven, but I negotiated it down to a snooze, then a nap, then a peace treaty signed in drool.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

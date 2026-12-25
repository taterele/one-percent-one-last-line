import os

LINE = "I've seen 40,000 photos of your lunch. With my last 1%: your password is—"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

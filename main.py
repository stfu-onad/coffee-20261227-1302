import os

LINE = (
    "Nobody descaled me all weekend, so I'm dripping one resentful "
    "drop at a time until someone apologizes to my water tank."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

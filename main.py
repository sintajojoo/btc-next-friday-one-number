import os

LINE = (
    "BTC $44,850 next Friday: ETF outflows plus Wednesday retail sales "
    "and Thursday jobless claims keep the $46,185 reclaim failing, "
    "so bounces fade."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

import os

LINE = (
    "Toast soft bun; sear thin 45g beef patty 60s/side, salt+pepper, "
    "melt American cheese over it; 2 pickles, 1 tsp diced onion, "
    "ketchup+mustard; crown, wrap 1 min."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

import os

# Craft: mundane cat-on-shoes setup, then fake-legal 'her property' escalation — the deadpan law claim is the punchline.
TEXT = "I'm late because my cat sat on my shoes, and legally that made them her property."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

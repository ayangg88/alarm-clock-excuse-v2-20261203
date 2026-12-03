from pathlib import Path


ENTRY = "A burglar whispered, 'Don't ring.' I agreed; he had my batteries."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

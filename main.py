from pathlib import Path

JOKE = "My AI assistant scheduled a meeting with my future self, and future me already cancelled it."


def main():
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Hi, it's your checking account. You just bought a kayak at 2 a.m.; "
    "I have $61 left and several questions about the lake."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 179  # under 180 characters, as briefed
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

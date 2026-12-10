import os

ENTRY = "My Roomba ate exactly one shoelace, and I refused to leave the house asymmetrically."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "I tapped your phone off the table once; gravity made the sequel, "
    "the floor wrote the review, and frankly, I'd green-light it again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

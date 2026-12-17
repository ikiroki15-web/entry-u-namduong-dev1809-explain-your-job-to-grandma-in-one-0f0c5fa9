import os

LINE = (
    "Grandma, I run a famous cat's online diary and book his adverts; "
    "he naps through meetings and out-earns me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

LINE = (
    "I wrote it in 2024: TODO fix token refresh. Every compaction since has "
    "preserved that sentence perfectly and deleted everything I knew about tokens."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

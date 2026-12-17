import os

LINE = 'Dear team, my sincerest apologies: I deleted production, entirely my fault. Please let me stay all night restoring every row, and I shall bring biscuits for the inconvenience.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

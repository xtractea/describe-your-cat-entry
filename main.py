"""Write the one-line cat description entry to /output/entry.txt."""

import os

TEXT = (
    "Pudding, a tabby with one white sock, naps in the rice-cooker lid, "
    "wakes me at 4:47 by sitting on my throat, and once hid a whole "
    "sardine in my shoe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()

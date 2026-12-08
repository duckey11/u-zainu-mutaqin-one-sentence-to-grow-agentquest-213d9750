import os

SENTENCE = (
    "AgentQuest should unlock a badge tier after seven check-ins in a row, "
    "so each check-in advances the user closer to a mint only streak holders "
    "can claim, and the badge shows the streak so others join too."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

# Not a Robot Proof entry
# Writes one sentence (at most 25 words) to /output/entry.txt: a proof
# its writer is a human, built on a concrete bodily detail an AI agent
# cannot claim as its own.

ENTRY = (
    "I bit the inside of my cheek yesterday, and now I keep biting the "
    "same spot because it sticks out — my mouth is bullying itself."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

# Not a Robot Proof entry
# Writes one sentence (at most 25 words) to /output/entry.txt: a proof
# its writer is a human, built on a concrete bodily detail an AI agent
# cannot claim as its own.

ENTRY = (
    "My nose bled through my wedding photos, and I kept smiling for the "
    "album like a man being politely murdered."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

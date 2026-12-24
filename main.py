import os

# Santa's own cheerful voice opens the excuse, so the subject is clear at once.
# The hamster is the wrong gift, and the parents' thank-you note is the twist.
# That final note lands the laugh in the last few words, with no second joke.
ENTRY = (
    "Ho ho ho, sorry, dear: you asked for a little brother, "
    "so I brought a hamster, and your parents already sent me a thank-you note."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

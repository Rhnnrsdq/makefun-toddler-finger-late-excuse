"""Entry: funniest one-line late excuse."""
import os

TEXT = ("Sorry I'm late: a toddler on the train fell asleep holding my finger, "
        "his mom begged me not to move, and I'm calling from the airport.")


def main():
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

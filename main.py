import sys

LINE = (
    "I'm less a fridge than a mailbox for Future You, crammed with half an onion, "
    "two limp fries, and a yogurt labeled 'still good tomorrow' — he moved "
    "and left no forwarding address."
)

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

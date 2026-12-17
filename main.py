import os

# Angle: the last cookie fakes being stale so nobody eats it (NOT self-sacrifice).
TEXT = "The last cookie survived by faking stale \u2014 three days of looking sad, and nobody dares eat it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()

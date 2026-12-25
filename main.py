import os
TEXT = "I didn't burn it, I gave your bread a tan and a backstory; the smoke alarm is just jealous of my range."
def main():
    assert len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()

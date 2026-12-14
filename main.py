import os
ENTRY = "I rang at 7, you snoozed me nine times and threw me at the wall — I'm not late, I'm in witness protection under your bed."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
if __name__ == "__main__":
    main()

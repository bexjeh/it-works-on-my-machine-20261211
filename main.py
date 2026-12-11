# One line, written to entry.txt: the excuse after "it works on my machine".
import os

ENTRY = "because my laptop's warm cache and one undocumented env var did all the work, and it died at 3:07 a.m. in front of the CFO."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

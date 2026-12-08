# One-Line Memecoin Pitch
# An invented memecoin name with a one-sentence pitch, straight-faced.
# The name and the pitch need each other: the coin keeps coming back from extinction.
# Holders digging it up is the pitch and the punchline at once.
import os

TEXT = "FOMOsaurus: the coin that goes extinct every cycle and somehow comes back bigger, because holders keep digging it up."
LIMIT = 160

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()

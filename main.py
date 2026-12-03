"""One-Pound Banana Cake: five pounds, grams, and a moist crumb."""
import os, sys
ENTRY = ("One-Pound Banana Cake. Beat 1 lb (454 g) soft butter with 1 lb (454 g) sugar for 3 minutes until pale and fluffy. "
    "Beat in 1 lb (454 g) eggs, about 8, one at a time. Mash 1 lb (454 g) very ripe bananas, black-speckled and fragrant, and fold in. "
    "Fold in 1 lb (454 g) plain flour with 1 tsp baking powder and a pinch of salt until just mixed. "
    "Scrape into a lined 23 cm loaf tin, smooth the top, and bake at 170°C (340°F) for 60–70 minutes until deep golden, risen, and a skewer comes out clean. "
    "Cool 15 minutes in the tin. The crumb is dense, moist and darkly caramel-sweet, banana bread's richer cousin. "
    "Variations: fold in 100 g toasted walnuts; or swirl 2 tbsp Nutella through the batter. "
    "Tips: ripe bananas keep the crumb moist; room-temperature eggs stop curdling and help an even rise; rest the batter 10 minutes so the banana flavour blooms.")
MAX_LEN = 1000
REQUIRED_PARTS = ("1 lb (454 g) soft butter", "1 lb (454 g) sugar", "1 lb (454 g) eggs",
    "1 lb (454 g) very ripe bananas", "1 lb (454 g) plain flour", "170", "Variations:", "Tips:")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(text):
    """Check the recipe's basic shape: present, within length, clean text."""
    if text.strip() == "": reject("recipe is blank")
    if len(text) > MAX_LEN: reject(f"recipe runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in text): reject("recipe carries a control character")
    try: text.encode("utf-8")
    except UnicodeEncodeError: reject("recipe is not UTF-8 encodable")
def validate_marks(text):
    """Check every required part of the five-pound recipe is still present."""
    for part in REQUIRED_PARTS:
        if part not in text: reject(f"recipe must keep {part}")
    if not text.endswith("."): reject("recipe must close with a period")
def check_entry(text):
    """Run the shape and marks checks in order before anything is written."""
    validate_shape(text); validate_marks(text)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()

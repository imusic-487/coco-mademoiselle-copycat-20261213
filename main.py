import os

ENTRY = """Coco Mademoiselle at Home (30 ml)
Need: spray bottle, small glass, dropper, coffee filter, 25 ml perfumer's alcohol (or 190-proof vodka), oils below.
Twist: make a creamy lychee bridge first so patchouli stays soft; add citrus last for sparkle.
1. Base in glass: white musk 12 drops, vanilla 10, patchouli 8, vetiver 4.
2. Stir in lychee 8 drops, the bridge to the flowers.
3. Heart: May rose 14, jasmine 10; swirl 1 minute.
4. Add alcohol slowly; cover and rest 20 minutes.
5. Top: Sicilian orange 16, bergamot 12; stir.
6. Filter into bottle; rest 2 hours, shake, spray same afternoon.
Orange-bergamot sparkles, rose-jasmine-lychee blooms, patchouli-vetiver-vanilla-musk lingers. Too sharp? +2 musk. Too sweet? +2 bergamot. Patch-test; keep from flame."""

def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "output", "entry.txt"))
    last = None
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            return
        except OSError as exc:
            last = exc
    raise last

if __name__ == "__main__":
    main()

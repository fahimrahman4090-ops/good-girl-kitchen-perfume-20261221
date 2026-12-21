"""Write the Good Girl-inspired kitchen perfumery recipe entry."""
from pathlib import Path

TEXT = """Good Girl-inspired (not the original) — 30g batch
Use fragrance oils/absolute dilutions, not raw foods.
Almond 0.60g; coffee 0.45g; tuberose 0.90g; jasmine sambac 0.75g; tonka bean 0.60g; cacao 0.45g; vanilla 0.75g; perfumer's alcohol 25.50g.
Total fragrance 4.50g (15%); batch 30.00g.
1) Weigh alcohol into a clean glass bottle. Add tonka, vanilla, cacao; swirl.
2) Add tuberose and jasmine sambac, then almond and coffee. Cap; shake gently 1 minute. No heat.
3) Macerate in a cool dark cupboard 4 weeks, shaking 10 seconds daily in week 1, then weekly. Rest 48 hours before use; decant/filter if cloudy.
Label and date the bottle. Test on paper first: almond/coffee open, tuberose/jasmine bloom, tonka/cacao/vanilla dry down.
Safety: alcohol is flammable—no flames, keep sealed. Patch-test 1 spray on inner elbow; wait 24h. Stop if red/itchy. Avoid eyes, broken skin and children; almond/tonka/vanilla can allergen-sensitise."""

def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip()
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka", "cacao", "vanilla"):
        assert note in TEXT.lower(), note
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    assert read_back == TEXT
    assert 1 <= len(read_back) <= 1000
    print(f"Wrote {len(read_back)} characters to {out}")
    print(read_back)

if __name__ == "__main__":
    main()

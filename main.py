import os

ENTRY = """Luxury Vanilla-Coffee Room Scent (simmer pot, room only)
Ingredients: 500 ml water; 2 tbsp ground coffee; 1 tsp vanilla extract; 1 cinnamon stick; 2 strips orange peel; 1 tsp brown sugar; pinch of salt.
Steps: 1) Add everything to a small pot. 2) Bring just to a simmer, then keep on the lowest heat 20-30 minutes; never boil hard. 3) Top up with hot water as it reduces, and strain before reheating once more.
Scent: warm cafe vanilla over dark coffee, softened by orange and cinnamon — cosy, not sweet-shop.
Safety: room scent only, do not apply to skin; never leave the pot unattended."""

def validate(entry):
    assert 1 <= len(entry) <= 800, "gate 1-800 chars"
    assert "room only" in entry and "Scent:" in entry

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
print(len(ENTRY))

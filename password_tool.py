import re

pwd = input("Enter password to test: ").strip()
score = sum([
    len(pwd) >= 8,
    len(pwd) >= 12,
    bool(re.search(r"[a-z]", pwd)),
    bool(re.search(r"[A-Z]", pwd)),
    bool(re.search(r"\d", pwd)),
    bool(re.search(r"[^a-zA-Z0-9]", pwd)),
])
rating = "Weak" if score <= 2 else ("Moderate" if score <= 4 else "Strong")
print(f"Strength: {rating} ({score}/6)")

words = [w.strip() for w in input("Keywords (comma separated): ").split(",") if w.strip()]
years = [y.strip() for y in input("Years (comma separated): ").split(",") if y.strip()]
leet = str.maketrans({"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"})

out = set()
for w in words:
    for v in {w, w.capitalize(), w.translate(leet), w.capitalize().translate(leet)}:
        out.add(v)
        for y in years:
            out.add(f"{v}{y}")
            out.add(f"{v}@{y}")

with open("custom_wordlist.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(sorted(out)))

print(f"Saved {len(out)} words to custom_wordlist.txt")

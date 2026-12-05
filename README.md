# Orkhon Script Transliterator 𐱅𐰇𐰼𐰰

A phonetic and historical orthography-based Old Turkic (Orkhon) script transliterator.

### [Launch Live Web App (No Installation Required)](https://YOUR_USERNAME.github.io/orkhon-transliterator/)

---

## Features
* **Historical Lexicon:** Core Old Turkic concepts, titles, and proper nouns (*Tengri, Khagan, Börü, Budun, Kut, Sü, Ötüken*) map directly to attested Orkhon inscription spellings.
* **Phonetic Harmony Engine:** Automatically selects back-vowel or front-vowel consonant runes based on syllable harmony.
* **Ligatures & Special Syllables:** Handles single-glyph clusters including `ok/uk/ko/ku` (𐰸), `ök/ük/kö/kü` (𐰜), `nd/nt` (𐰦), `nç` (𐰨), `ld/lt` (𐰡), and `ng/ñ` (𐰭).
* **Classical Orthography Mode:** Supports omitting medial `a/e` vowels, inserting traditional word separators (`⁚`), and Right-to-Left (RTL) rendering.

---

## Installation & CLI Usage

Install locally as a Python package:

```bash
git clone https://github.com
cd orkhon-transliterator
pip install .
```

### Command Line
```bash
orkhon "Tengri biz menen"
# Output: 𐱅𐰭𐰼𐰃⁚𐰋𐰃𐰔⁚𐰢𐰤𐰤
```

### Python API
```python
from orkhon import transliterate

print(transliterate("Türk budun", classic=True))
```

# Ancient Scripts Transliterator

A phonetic and historical orthography-based transliteration engine and web interface for Old Turkic (Orkhon) and Elder Futhark scripts.

**Live Web App:** https://marcus-cato.github.io/ancient-scripts/

## Overview

This repository includes a dependency-free browser application (`index.html`) supporting both Old Turkic (Orkhon) and Elder Futhark, alongside an installable Python package (`orkhon-transliterator`) for programmatic and command-line Old Turkic transliteration. Rather than performing naive character-by-character replacement, the engine implements historical spelling conventions, vowel harmony rules, and lexical overrides.

## Repository Structure

```text
ancient-scripts/
├── index.html              # Single-file web application (Orkhon & Elder Futhark)
├── pyproject.toml          # Python package configuration and CLI entry point
└── orkhon/
    ├── __init__.py         # Package exports (transliterate, DICTIONARY)
    ├── engine.py           # Core transliteration logic and CLI handler
    └── dictionary.py       # Historical lexical mappings
```

## Transliteration Logic

### Old Turkic (Orkhon)
* **Lexical Dictionary:** Prioritizes historically attested spellings and Old Turkic equivalents for core vocabulary, titles, and common expressions (e.g., *tengri* -> `𐱅𐰭𐰼𐰃`, *türk* -> `𐱅𐰇𐰼𐰰`, *börü* -> `𐰋𐰇𐰼𐰇`).
* **Vowel Harmony & Consonant Selection:** Dynamically selects back-vowel or front-vowel consonant variants (`b`, `d`, `g`, `k`, `l`, `n`, `r`, `s`, `t`, `y`) based on adjacent vowels within each word.
* **Ligatures & Digraphs:** Maps consonant clusters and labialized velar syllables (`ok/uk/ko/ku` -> `𐰸`, `ök/ük/kö/kü` -> `𐰜`, `nç` -> `𐰨`, `nd/nt` -> `𐰦`, `ld/lt` -> `𐰡`, `ng/ñ` -> `𐰭`, `ny` -> `𐰪`).
* **Orthographic Vowel Omission:** In classic mode, omits medial `a` and `e` characters in accordance with Orkhon inscriptions, retaining them only in word-initial or word-final positions.
* **Word Separator & Direction:** Uses the historical two-dot punctuation mark (`⁚`, `U+205A`) as a word delimiter and renders right-to-left (`RTL`) in the web interface.

### Elder Futhark (Web Interface)
* **Proto-Germanic Lexical Overrides:** Maps foundational English terms to reconstructed Proto-Germanic forms (e.g., *god* -> `ᚨᚾᛋᚢᛉ`, *wolf* -> `ᚹᚢᛚᚠᚨᛉ`, *rune* -> `ᚱᚢᚾᛟ`).
* **Phonetic Normalization:** Normalizes modern Latin orthography (`qu` -> `kw`, `c` -> `k`, `x` -> `ks`, `v` -> `w`, `y` -> `j`) and collapses double consonants prior to runic conversion.
* **Word Separator & Direction:** Uses the single-dot runic separator (`᛫`, `U+16EB`) and renders left-to-right (`LTR`).

## Python Package

### Installation

Requires Python 3.8 or higher.

```bash
git clone https://github.com
cd ancient-scripts
pip install .
```

### Command-Line Usage

```bash
orkhon "Tengri biz menen"
```

### Python API

```python
from orkhon import transliterate, DICTIONARY

# Standard transliteration (classic orthography, two-dot delimiter)
text = transliterate("Tengri biz menen")

# Custom options
text_custom = transliterate(
    "Kül Tigin",
    classic=True,      # Omit medial a/e vowels (default: True)
    delimiter="⁚",     # Word separator (default: "⁚")
    rtl=False          # Reverse string order for raw LTR display (default: False)
)
```

## Web Application

Open `index.html` directly in any modern browser or serve the directory locally:

```bash
python -m http.server 8000
```

## Unicode & Font Support

Rendered glyphs rely on the **Old Turkic** (`U+10C00`–`U+10C4F`) and **Runic** (`U+16A0`–`U+16FF`) Unicode blocks. If characters appear as missing glyph boxes (`□`), install *Noto Sans Old Turkic* and *Noto Sans Runic*.

## Author

Marcus Cornelius Cato

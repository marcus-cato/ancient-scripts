import re
import sys
from .dictionary import DICTIONARY

BACK_VOWELS = set("aıou")
FRONT_VOWELS = set("eiöü")
ALL_VOWELS = BACK_VOWELS | FRONT_VOWELS

VOWELS = {
    "a": "𐰀", "e": "𐰀",
    "ı": "𐰃", "i": "𐰃",
    "o": "𐰆", "u": "𐰆",
    "ö": "𐰇", "ü": "𐰇",
}

CONSONANTS = {
    "b": ("𐰉", "𐰋"),
    "d": ("𐰑", "𐰓"),
    "g": ("𐰍", "𐰏"),
    "ğ": ("𐰍", "𐰏"),
    "k": ("𐰴", "𐰚"),
    "l": ("𐰞", "𐰠"),
    "n": ("𐰣", "𐰤"),
    "r": ("𐰺", "𐰼"),
    "s": ("𐰽", "𐰾"),
    "t": ("𐱃", "𐱅"),
    "y": ("𐰖", "𐰘"),
    "c": ("𐰲", "𐰲"),
    "ç": ("𐰲", "𐰲"),
    "f": ("𐰯", "𐰯"),
    "h": ("𐰴", "𐰚"),
    "j": ("𐰔", "𐰔"),
    "m": ("𐰢", "𐰢"),
    "p": ("𐰯", "𐰯"),
    "ş": ("𐱁", "𐱁"),
    "v": ("𐰉", "𐰋"),
    "z": ("𐰔", "𐰔"),
}

DIGRAPHS = {
    "nç": "𐰨",
    "nd": "𐰦",
    "nt": "𐰦",
    "ld": "𐰡",
    "lt": "𐰡",
    "ng": "𐰭",
    "ñ": "𐰭",
    "ny": "𐰪",
    "sh": "𐱁",
    "ch": "𐰲",
}


def _normalize(text: str) -> str:
    return text.replace("I", "ı").replace("İ", "i").lower()


def _is_back_word(word: str) -> bool:
    for ch in word:
        if ch in BACK_VOWELS:
            return True
        if ch in FRONT_VOWELS:
            return False
    return True


def _transliterate_word(word: str, classic: bool = True) -> str:
    clean = re.sub(r"[^\wçğıöşüñ]", "", _normalize(word))
    if not clean:
        return ""

    if clean in DICTIONARY:
        return DICTIONARY[clean]

    is_back = _is_back_word(clean)
    result = []
    i = 0
    length = len(clean)

    while i < length:
        if i + 1 < length:
            pair = clean[i : i + 2]
            if pair in ("ok", "uk", "ko", "ku"):
                result.append("𐰸")
                i += 2
                continue
            if pair in ("ök", "ük", "kö", "kü"):
                result.append("𐰜")
                i += 2
                continue
            if pair in DIGRAPHS:
                result.append(DIGRAPHS[pair])
                i += 2
                continue

        ch = clean[i]

        if ch in ALL_VOWELS:
            if ch in ("a", "e") and classic:
                if i == 0 or i == length - 1:
                    result.append(VOWELS[ch])
            else:
                result.append(VOWELS[ch])
            i += 1
            continue

        if ch in CONSONANTS:
            local_back = is_back
            for j in range(i + 1, length):
                if clean[j] in BACK_VOWELS:
                    local_back = True
                    break
                if clean[j] in FRONT_VOWELS:
                    local_back = False
                    break
            else:
                for j in range(i - 1, -1, -1):
                    if clean[j] in BACK_VOWELS:
                        local_back = True
                        break
                    if clean[j] in FRONT_VOWELS:
                        local_back = False
                        break

            pair_glyphs = CONSONANTS[ch]
            result.append(pair_glyphs[0] if local_back else pair_glyphs[1])
            i += 1
            continue

        result.append(ch)
        i += 1

    return "".join(result)


def transliterate(text: str, classic: bool = True, delimiter: str = "⁚", rtl: bool = False) -> str:
    words = text.split()
    converted = [_transliterate_word(w, classic=classic) for w in words]
    converted = [w for w in converted if w]
    output = delimiter.join(converted)
    return output[::-1] if rtl else output


def cli():
    if len(sys.argv) < 2:
        print('Usage: orkhon "Text to transliterate"')
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    print(transliterate(query))

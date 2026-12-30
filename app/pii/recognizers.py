import re
from app.pii.verhoeff import is_valid

# Order matters: earlier types win when matches overlap
PATTERNS = {
    "UPI": r"(?<![\w.-])[\w.-]{2,256}@[A-Za-z]{2,64}(?![\w-]|\.\w)",
    "AADHAAR": r"(?<![\w+])(?<!\d[ -])\d{4}[ -]?\d{4}[ -]?\d{4}(?![ -]?\d)",
    "PAN": r"\b[A-Za-z]{5}\d{4}[A-Za-z]\b",
    "PHONE": r"(?<![\w+])(?:\+91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\d)",
}
AADHAAR_WORDS = re.compile(r"aadhaa?r|adhaa?r|uidai", re.IGNORECASE)

def find(text: str) -> list[tuple[int, int, str]]:
    found = []
    for kind, pattern in PATTERNS.items():
        for m in re.finditer(pattern, text):
            start, end = m.span()
            if kind == "AADHAAR":
                nearby = text[max(0, start - 30):end + 30]
                if not (is_valid(m.group()) or AADHAAR_WORDS.search(nearby)):
                    continue
            if all(end <= s or start >= e for s, e, _ in found):
                found.append((start, end, kind))
    return sorted(found)
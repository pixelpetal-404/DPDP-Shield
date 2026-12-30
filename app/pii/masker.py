from app.pii.recognizers import find

def mask(text: str) -> tuple[str, dict[str, str]]:
    mapping = {}   # placeholder -> original value
    seen = {}      # original value -> placeholder
    counts = {}
    parts, last = [], 0
    for start, end, kind in find(text):
        value = text[start:end]
        if value not in seen:
            counts[kind] = counts.get(kind, 0) + 1
            seen[value] = f"[{kind}_{counts[kind]}]"
            mapping[seen[value]] = value
        parts.append(text[last:start] + seen[value])
        last = end
    parts.append(text[last:])
    return "".join(parts), mapping

def unmask(text: str, mapping: dict[str, str]) -> str:
    for placeholder, value in mapping.items():
        text = text.replace(placeholder, value)
    return text
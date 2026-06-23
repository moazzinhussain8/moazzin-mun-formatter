import re

text = text.strip()

def clean_text(text):

    if not text:
        return ""

    lines = []

    for line in text.split("\n"):

        line = line.strip()

        if not line:
            continue

        line = re.sub(r"\s+", " ", line)

        line = re.sub(r"[,.]{2,}", ".", line)

        line = line.capitalize()

        if line[-1] not in ".!?":
            line += "."

        lines.append(line)

    return "\n".join(lines)
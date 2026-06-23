import re


def clean_text(text):

    if not text:
        return ""

    text = text.strip()

    lines = []

    for line in text.split("\n"):

        line = line.strip()

        if not line:
            continue

        line = re.sub(r"\s+", " ", line)

        line = re.sub(r"[,.]{2,}", ".", line)

        line = (
            line[0].upper()
            + line[1:]
        )

        if line[-1] not in ".!?":
            line += "."

        lines.append(line)

    return "\n".join(lines)
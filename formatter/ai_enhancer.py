import re


def enhance_text_ai(text):

    if not text:
        return ""

    lines = []

    for line in text.split("\n"):

        line = line.strip()

        if not line:
            continue

        # Remove duplicate spaces
        line = re.sub(
            r"\s+",
            " ",
            line
        )

        # Remove repeated punctuation
        line = re.sub(
            r"[,.]{2,}",
            ".",
            line
        )

        # Capitalize first letter only
        line = (
            line[0].upper()
            + line[1:]
        )

        # Ensure punctuation
        if line[-1] not in ".!?":
            line += "."

        lines.append(
            line
        )

    return "\n".join(
        lines
    )
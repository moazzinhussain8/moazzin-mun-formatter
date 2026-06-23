PREAMBULATORY = [
    "recognizing",
    "recalling",
    "alarmed",
    "concerned",
    "aware",
    "noting",
    "observing",
    "guided"
]

OPERATIVE = [
    "encourages",
    "requests",
    "calls upon",
    "urges",
    "recommends",
    "supports",
    "decides",
    "demands"
]


def classify_text(preambles_text, clauses_text):

    preambles = []
    clauses = []

    for line in preambles_text.split("\n"):

        line = line.strip()

        if not line:
            continue

        lower = line.lower()

        if any(
            lower.startswith(k)
            for k in PREAMBULATORY
        ):
            preambles.append(line)

        else:
            preambles.append(line)

    for line in clauses_text.split("\n"):

        line = line.strip()

        if not line:
            continue

        lower = line.lower()

        if any(
            lower.startswith(k)
            for k in OPERATIVE
        ):
            clauses.append(line)

        else:
            clauses.append(line)

    return preambles, clauses
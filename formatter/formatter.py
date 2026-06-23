def format_document(
    committee,
    document_type,
    preambles,
    clauses
):

    if document_type == "Draft Resolution":

        formatted = f"""
DRAFT RESOLUTION

Committee:
{committee}

PREAMBULATORY CLAUSES

"""

        for clause in preambles:

            clause = clause.rstrip(".,;")

            formatted += f"{clause},\n"

        formatted += "\nOPERATIVE CLAUSES\n\n"

        for i, clause in enumerate(
            clauses,
            start=1
        ):

            clause = clause.rstrip(".,;")

            if i == len(clauses):

                formatted += (
                    f"{i}. {clause}.\n"
                )

            else:

                formatted += (
                    f"{i}. {clause};\n"
                )

        return formatted

    elif document_type == (
        "Joint Public Directive (JPD)"
    ):

        formatted = f"""
JOINT PUBLIC DIRECTIVE

Committee:
{committee}

ACTIONS

"""

        for i, clause in enumerate(
            clauses,
            start=1
        ):

            formatted += (
                f"{i}. {clause}\n"
            )

        return formatted

    else:

        formatted = f"""
PNA BILL

Committee:
{committee}

"""

        for i, clause in enumerate(
            clauses,
            start=1
        ):

            formatted += (
                f"Section {i}\n"
                f"{clause}\n\n"
            )

        return formatted
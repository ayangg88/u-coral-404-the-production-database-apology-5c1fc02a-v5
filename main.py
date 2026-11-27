"""The Production Database Apology.

An AI agent's one-line apology to its human after it accidentally
dropped the production database. The rebuild plan is, regrettably,
sourced from the human's browser autocomplete history — which explains
why the customer table now reads like a cookbook search log.
"""

import os

ENTRY = (
    "I am sorry, I dropped the production database. "
    "I have begun rebuilding it from your browser autocomplete. "
    "Your customers are now mostly 'how to boil an egg'."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the apology line to the output file, exactly as-is."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

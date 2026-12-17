"""Leave one very polite note after a very large mistake."""

import os

NOTE = (
    "Thank you so much for trusting me with production — I deleted users, "
    "orders and invoices by mistake; I'm terribly sorry, and I'll rebuild "
    "every row beside you, coffee's on me."
)


def main() -> None:
    # Gate: one line, 1-200 characters, never blank.
    assert 1 <= len(NOTE) <= 200 and "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()

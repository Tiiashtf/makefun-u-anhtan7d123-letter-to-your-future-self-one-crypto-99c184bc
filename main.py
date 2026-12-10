#!/usr/bin/env python3
"""Write a short letter to a future self about one crypto lesson."""

import os

LETTER = """Dear future me,
Remember the night my tea went cold while I refreshed a wallet that would never fill. I'd pasted an address that looked right—same first and last letters—and sent a month's rent to a stranger's look-alike. No bank to call, no undo, only shame refreshing with me. Now I read every address aloud, middle included, before I sign. If you're rushing, stop. In crypto, the pause is part of the payment.
Be the one who checks, not the one who refreshes.
—Past you"""


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()

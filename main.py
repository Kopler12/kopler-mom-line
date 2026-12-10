#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it at the dinner table.
"""

import os

ENTRY = (
    "Makan dulu, nasinya udah dingin dari tadi \u2014 kamu itu main HP terus, "
    "Ibu ngomong sama tembok apa sama kamu?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
# Entry ini dipilih karena kalimatnya pendek, langsung dikenali siapa pun, dan terasa jujur tanpa perlu penjelasan tambahan.
# Baris ini juga menangkap momen khasnya: nasi di meja sudah dingin, tapi teguran itu tetap hangat didengar.

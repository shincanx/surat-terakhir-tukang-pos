#!/usr/bin/env python3
"""Write the short-story entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

One complete short story (at most 1000 characters, Bahasa Indonesia):
Pak Hasan, the last postman of Kalijati village, delivers letters to
houses with no addresses, guided only by memory — until one rainy
afternoon he finds a letter addressed to himself, in his late wife's
handwriting. Deterministic: the same bytes every run.
"""

import os
import sys

ENTRY = (
    "Pak Hasan tukang pos terakhir di desa Kalijati. Ia mengantar surat "
    "ke rumah-rumah tanpa alamat, hanya mengandalkan ingatan: rumah biru "
    "Bu Sari, pohon mangga Pak Darto, jendela kuning miliknya sendiri. "
    "Suatu sore, di tengah hujan, ia menemukan satu surat terselip di dasar tas "
    "kulitnya \u2014 alamatnya rumahnya sendiri, tulisannya dikenalnya: "
    "tulisan tangan istrinya yang meninggal sepuluh tahun lalu. Isinya "
    "satu kalimat: \"Jangan lupa makan, dan jangan lupa berhenti menunggu "
    "surat dariku.\" Pak Hasan tertawa di tengah hujan, air matanya bercampur "
    "air hujan, surat itu basah di tangannya. Besok paginya, untuk pertama kali "
    "dalam tiga puluh tahun, ia mengantar surat terakhirnya: surat "
    "pengunduran dirinya sendiri."
)


def main():
    if not ENTRY.strip() or len(ENTRY) > 1000:
        print("entry violates the 1-1000 character limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

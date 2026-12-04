#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story to /output/entry.txt.

The program is deterministic and stdlib-only: it takes no input, makes
no network call, and always writes the same text. The story is an
original work written for this bounty, in Indonesian, about Mbok
Lastri, the keeper of the last oil lamp in Gang Melati, and the night
the fireflies came out.
"""

import os

STORY = (
    "Setiap sore, Mbok Lastri menyalakan lampu minyak di ujung Gang Melati, "
    "tempat lampu jalan mati sejak 1998. Anak-anak datang membawa buku, "
    "duduk melingkar di bawah cahayanya, membaca sampai nyamuk datang."
    "\n\n"
    "Suatu malam, angin meniup lampu itu padam. Anak-anak menahan napas. "
    "Gelap. Lalu, satu demi satu, kunang-kunang merayap keluar dari semak "
    "-- ratusan, seperti bintang jatuh ke gang sempit."
    "\n\n"
    "'Ternyata mereka menunggu gelap,' bisik Lastri."
    "\n\n"
    "Sejak malam itu, ia tidak lagi menyalakan lampu. Ia duduk di kursi "
    "rotan, menonton anak-anak mengejar cahaya kecil yang bergerak, tertawa "
    "setiap kali kunang-kunang hinggap di hidung mereka."
    "\n\n"
    "Ketika ditanya kenapa, ia tersenyum. 'Dulu aku yang menjaga cahaya. "
    "Sekarang giliran mereka.'"
    "\n\n"
    "Di ujung gang, lampu minyak itu tetap tergantung -- kosong, berdebu, "
    "dan tidak lagi dibutuhkan. Malam itu, seekor kunang-kunang hinggap di "
    "tangan Lastri yang keriput. Ia menatapnya lama, lalu membiarkannya terbang."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = STORY.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        raise ValueError(
            "story must be 1 to 1000 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("story must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

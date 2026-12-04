#!/usr/bin/env python3
"""Write the short-story entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

STORY = """Setiap malam Laras (8) memanjat tangga bambu ke atap seng, membawa toples selai kosong dan sendok. Ia ingin menangkap satu bintang jatuh untuk ditukar dengan suara Ibu, yang hilang sejak Ibu sakit dan hanya bisa tersenyum dari ranjang.

Malam itu sebutir cahaya benar-benar jatuh ke ember cucian. Plung! Laras mengangkatnya dengan sendok: seekor kunang-kunang sebesar kelereng, sayapnya gemetar.

"Kau bukan bintang," katanya kecewa. Ia membuka tutup toples.

Kunang itu tidak terbang pergi. Ia berputar tiga kali di atas kepala Laras, lalu meluncur turun, masuk lewat jendela, dan hinggap di bibir Ibu yang tertidur. Cahayanya berdenyut: kedip... kedip... seperti detak.

Ibu membuka mata. Bibirnya bergerak. Suara pertamanya setelah setahun bukan kata, melainkan tawa kecil.

Laras tertawa juga, menangis sambil memeluk toples kosongnya. Di luar, seribu kunang-kunang bangkit dari sawah dan naik pelan-pelan, mengisi langit yang tadi ia kira kehilangan satu bintang."""

assert 1 <= len(STORY) <= 1000


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()

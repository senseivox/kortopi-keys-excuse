#!/usr/bin/env python3
"""Entrypoint sandbox make.fun untuk entri teks Kortopi.

Menulis satu kalimat alasan dari suara kunci itu sendiri ke
/output/entry.txt, sesuai gate bounty (teks UTF-8, 1-200 karakter,
bukan hanya spasi). Folder output bisa dialihkan lewat variabel
lingkungan OUTPUT_DIR untuk pengujian lokal; di sandbox make.fun
variabel itu tidak diset sehingga output tetap /output/entry.txt.
Tidak ada jaringan atau kredensial di file ini.
"""
import os

ENTRY = (
    "Sorry, we locked ourselves in because Mrs Doyle was coming to "
    "feed Biscuit, and last time she left us in the cutlery drawer "
    "with the teaspoons, who still won't speak to us."
)
MAX_CHARS = 200


def main():
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entri kosong")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entri harus maks {MAX_CHARS} karakter, dapat {len(text)}")
    # Tepat satu kalimat: satu tanda akhir kalimat di ujung teks.
    if text[-1] not in ".!?" or sum(text.count(c) for c in ".!?") != 1:
        raise SystemExit("entri harus tepat satu kalimat")
    # Gate membaca UTF-8; pastikan teks memang bisa di-encode UTF-8.
    text.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()

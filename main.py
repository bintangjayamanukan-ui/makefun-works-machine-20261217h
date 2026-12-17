#!/usr/bin/env python3
"""Alasan satu baris kenapa README cuma bilang works on my machine."""

import os
import sys
from pathlib import Path

BATAS_BAWAH = 1
BATAS_ATAS = 280
NAMA_BERKAS = "entry.txt"

# Revisi 1: pengakuan dibuat lebih konkret dan memalukan -- script setup
# dihapus, semua variabel jadi data2, dan mesin ini satu-satunya saksi.
ALASAN = (
    "Because 'works on my machine' was the only honest line left after "
    "I deleted the setup script, renamed every variable data2, and "
    "realised my machine is the only one that knows the ritual."
)


def periksa_alasan(teks):
    """Pastikan alasan tepat satu baris dan berada dalam batas gate."""
    if not isinstance(teks, str):
        raise TypeError("alasan harus berupa teks")
    bersih = teks.strip()
    if "\n" in bersih or "\r" in bersih:
        raise ValueError("alasan harus tepat satu baris")
    if len(bersih) < BATAS_BAWAH:
        raise ValueError("alasan tidak boleh kosong")
    if len(bersih) > BATAS_ATAS:
        raise ValueError("alasan melewati 280 karakter")
    if "  " in bersih or "\t" in bersih:
        raise ValueError("spasi ganda dan tab tidak diperbolehkan")
    # Revisi 2: kunci bentuk pengakuannya -- diawali Because, menyebut
    # frasa README-nya apa adanya, dan berakhir sebagai satu kalimat utuh.
    if not bersih.startswith("Because "):
        raise ValueError("alasan harus diawali pengakuan Because")
    if "works on my machine" not in bersih.lower():
        raise ValueError("alasan harus menyebut frasa README-nya")
    if not bersih.endswith("."):
        raise ValueError("alasan satu napas harus diakhiri titik")
    return bersih


def pilih_direktori_keluaran():
    """Hormati MAKEFUN_OUTPUT_DIR, lalu /output, lalu folder kerja."""
    dari_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if dari_env:
        tujuan = Path(dari_env).expanduser()
        tujuan.mkdir(parents=True, exist_ok=True)
        return tujuan
    folder_output = Path("/output")
    if folder_output.is_dir() and os.access(folder_output, os.W_OK):
        return folder_output
    return Path.cwd()


def tulis_entri(alasan):
    """Tulis alasan tervalidasi ke entry.txt dan verifikasi isinya."""
    folder = pilih_direktori_keluaran()
    jalur = folder / NAMA_BERKAS
    jalur.write_text(alasan + "\n", encoding="utf-8")
    terbaca = jalur.read_text(encoding="utf-8").strip()
    if terbaca != alasan:
        raise OSError("isi entry.txt tidak sama dengan alasan")
    return jalur


def main():
    try:
        alasan_final = periksa_alasan(ALASAN)
        tulis_entri(alasan_final)
    except (TypeError, ValueError, OSError) as galat:
        print(f"gagal: {galat}", file=sys.stderr)
        return 1
    print(alasan_final)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

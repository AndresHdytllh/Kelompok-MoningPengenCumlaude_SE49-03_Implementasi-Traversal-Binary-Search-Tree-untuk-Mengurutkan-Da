import csv
import time
from collections import OrderedDict
from pathlib import Path

from flask import Flask, render_template, request

from bst import BST

BASE = Path(__file__).parent
CSV_PATH = BASE / "data" / "package_tourism.csv"

app = Flask(__name__)

MODE = {
    "preorder": {"judul": "Preorder"},
    "inorder": {"judul": "Inorder"},
    "postorder": {"judul": "Postorder"},
}


def muat_destinasi():
    """Indexing dataset: satu baris = satu paket wisata (maks. 5 destinasi).

    Dataset tidak punya kolom jumlah kunjungan, jadi kunjungan = banyaknya paket
    wisata yang memuat destinasi tersebut.
    """
    data = OrderedDict()
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            kota = row["City"].strip()
            paket = int(row["Package"])
            for i in range(1, 6):
                nama = (row.get(f"Place_Tourism{i}") or "").strip()
                if not nama:
                    continue
                d = data.setdefault(
                    nama, {"nama": nama, "kota": kota, "kunjungan": 0, "paket": []}
                )
                if paket in d["paket"]:
                    continue
                d["kunjungan"] += 1
                d["paket"].append(paket)
    return list(data.values())


def bangun_bst(items):
    pohon = BST()
    for d in items:
        pohon.insert(d)
    return pohon


DESTINASI = muat_destinasi()
KOTA = sorted({d["kota"] for d in DESTINASI})
POHON = {"Semua": bangun_bst(DESTINASI)}
for k in KOTA:
    POHON[k] = bangun_bst([d for d in DESTINASI if d["kota"] == k])


@app.route("/")
def index():
    mode = request.args.get("traversal", "inorder")
    if mode not in MODE:
        mode = "inorder"
    kota = request.args.get("kota", "Semua")
    if kota not in POHON:
        kota = "Semua"
    urut = "turun" if request.args.get("urut") == "turun" and mode == "inorder" else "naik"
    metode = "iteratif" if request.args.get("metode") == "iteratif" else "rekursif"
    q = request.args.get("q", "").strip().lower()
    batas = request.args.get("batas", "50")

    pohon = POHON[kota]
    mulai = time.perf_counter()
    hasil, panggilan = pohon.telusuri(mode, desc=(urut == "turun"), metode=metode)
    waktu_ms = (time.perf_counter() - mulai) * 1000

    baris = [(i, d) for i, d in enumerate(hasil, start=1)]
    if q:
        baris = [(i, d) for i, d in baris if q in d["nama"].lower()]
    total_cocok = len(baris)
    if batas != "semua":
        try:
            baris = baris[: int(batas)]
        except ValueError:
            batas = "50"
            baris = baris[:50]

    return render_template(
        "index.html",
        mode=mode, info=MODE[mode], modes=MODE,
        kota=kota, daftar_kota=["Semua"] + KOTA,
        urut=urut, q=request.args.get("q", ""), batas=batas,
        baris=baris, total_cocok=total_cocok,
        n=pohon.n, tinggi=pohon.tinggi(), panggilan=panggilan,
        waktu_ms=waktu_ms, metode=metode,
        label_langkah="Push ke stack" if metode == "iteratif" else "Panggilan rekursif", kunjungan_max=max(d["kunjungan"] for d in hasil),
    )


if __name__ == "__main__":
    app.run(debug=True)

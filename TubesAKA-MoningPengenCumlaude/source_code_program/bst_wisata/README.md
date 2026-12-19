# Traversal BST — Destinasi Wisata Indonesia

Website Flask (Python) untuk menelusuri BST hasil pengindeksan destinasi wisata
(Preorder / Inorder / Postorder, kompleksitas O(n)).

## Menjalankan
    pip install -r requirements.txt
    python app.py
Buka http://127.0.0.1:5000

## Struktur
- `bst.py`  : kelas Node, BST (insert, tinggi) dan tiga traversal
- `app.py`  : indexing CSV -> BST dan route web
- `templates/index.html` : tampilan
- `data/package_tourism.csv` : dataset

## Catatan
Dataset berisi paket wisata (Package, City, Place_Tourism1..5) tanpa kolom kunjungan.
Jumlah kunjungan = banyaknya paket yang memuat destinasi tersebut.

Metode traversal tersedia dalam dua cara: Rekursif dan Iteratif (stack manual).

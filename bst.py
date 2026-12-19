"""Binary Search Tree untuk indeks destinasi wisata + traversal Preorder/Inorder/Postorder."""
import sys

sys.setrecursionlimit(10000)


def kunci(d):
    # Kunci BST: jumlah kunjungan; nama dipakai sebagai pemecah seri (tie-breaker)
    # agar destinasi dengan kunjungan sama tetap punya urutan yang pasti.
    return (d["kunjungan"], d["nama"].lower())


class Node:
    __slots__ = ("data", "kiri", "kanan")

    def __init__(self, data):
        self.data = data
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self):
        self.root = None
        self.n = 0

    def insert(self, data):
        baru = Node(data)
        self.n += 1
        if self.root is None:
            self.root = baru
            return
        cur = self.root
        while True:
            if kunci(data) < kunci(cur.data):
                if cur.kiri is None:
                    cur.kiri = baru
                    return
                cur = cur.kiri
            else:
                if cur.kanan is None:
                    cur.kanan = baru
                    return
                cur = cur.kanan

    def tinggi(self):
        """Jumlah level pohon (dihitung per level, tanpa rekursi)."""
        if self.root is None:
            return 0
        level, tinggi = [self.root], 0
        while level:
            tinggi += 1
            level = [c for n in level for c in (n.kiri, n.kanan) if c]
        return tinggi

    def telusuri(self, mode, desc=False):
        """Mengembalikan (daftar_data, jumlah_panggilan_rekursif).

        Setiap node dikunjungi tepat sekali -> O(n).
        Panggilan rekursif = n node + (n + 1) pointer kosong = 2n + 1.
        """
        hasil = []
        panggilan = 0

        def preorder(n):  # Root -> Kiri -> Kanan
            nonlocal panggilan
            panggilan += 1
            if n is None:
                return
            hasil.append(n.data)
            preorder(n.kiri)
            preorder(n.kanan)

        def inorder(n):  # Kiri -> Root -> Kanan (naik)
            nonlocal panggilan
            panggilan += 1
            if n is None:
                return
            inorder(n.kiri)
            hasil.append(n.data)
            inorder(n.kanan)

        def inorder_turun(n):  # Kanan -> Root -> Kiri (turun)
            nonlocal panggilan
            panggilan += 1
            if n is None:
                return
            inorder_turun(n.kanan)
            hasil.append(n.data)
            inorder_turun(n.kiri)

        def postorder(n):  # Kiri -> Kanan -> Root
            nonlocal panggilan
            panggilan += 1
            if n is None:
                return
            postorder(n.kiri)
            postorder(n.kanan)
            hasil.append(n.data)

        if mode == "preorder":
            preorder(self.root)
        elif mode == "postorder":
            postorder(self.root)
        else:
            (inorder_turun if desc else inorder)(self.root)
        return hasil, panggilan

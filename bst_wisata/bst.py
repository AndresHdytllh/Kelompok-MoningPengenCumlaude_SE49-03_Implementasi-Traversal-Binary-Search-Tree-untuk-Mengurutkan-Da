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

    def telusuri_rekursif(self, mode, desc=False):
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

    def telusuri_iteratif(self, mode, desc=False):
        """Versi iteratif memakai stack sendiri (tanpa rekursi).

        Mengembalikan (daftar_data, jumlah_push_ke_stack). Tiap node di-push
        tepat sekali -> n push, tetap O(n).
        """
        hasil = []
        push = 0
        stack = []
        if self.root is None:
            return hasil, push

        if mode == "preorder":  # Root -> Kiri -> Kanan
            stack.append(self.root)
            push += 1
            while stack:
                n = stack.pop()
                hasil.append(n.data)
                if n.kanan:
                    stack.append(n.kanan)
                    push += 1
                if n.kiri:
                    stack.append(n.kiri)
                    push += 1

        elif mode == "postorder":  # Kiri -> Kanan -> Root
            cur, terakhir = self.root, None
            while stack or cur:
                if cur:
                    stack.append(cur)
                    push += 1
                    cur = cur.kiri
                else:
                    atas = stack[-1]
                    if atas.kanan and terakhir is not atas.kanan:
                        cur = atas.kanan
                    else:
                        hasil.append(atas.data)
                        terakhir = stack.pop()

        else:  # inorder: Kiri -> Root -> Kanan (atau dibalik bila desc)
            cur = self.root
            while stack or cur:
                if cur:
                    stack.append(cur)
                    push += 1
                    cur = cur.kanan if desc else cur.kiri
                else:
                    n = stack.pop()
                    hasil.append(n.data)
                    cur = n.kiri if desc else n.kanan
        return hasil, push

    def telusuri(self, mode, desc=False, metode="rekursif"):
        if metode == "iteratif":
            return self.telusuri_iteratif(mode, desc)
        return self.telusuri_rekursif(mode, desc)

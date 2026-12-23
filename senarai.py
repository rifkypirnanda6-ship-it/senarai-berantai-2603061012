# ISI SENDIRI: kelas Simpul, lalu kelas SenaraiBerantai
# dengan __init__, is_empty, size, sisip_awal, __str__
class Simpul:
    def __init__(self, data):
        self.data = data
        self.berikutnya = None


class SenaraiBerantai:
    def __init__(self):
        self.kepala = None

    def is_empty(self):
        return self.kepala is None

    def size(self):
        jumlah = 0
        simpul = self.kepala
        while simpul is not None:
            jumlah += 1
            simpul = simpul.berikutnya
        return jumlah

    def sisip_awal(self, data):
        baru = Simpul(data)
        baru.berikutnya = self.kepala
        self.kepala = baru

    def __str__(self):
        teks = ""
        simpul = self.kepala
        while simpul is not None:
            teks += str(simpul.data) + " → "
            simpul = simpul.berikutnya
        return teks + "None"

    # ISI SENDIRI: metode sisip_akhir dan cari.
    # Empat spasi di depan def.

        def sisip_akhir(self, data):
        baru = Simpul(data)
        if self.kepala is None:
            self.kepala = baru
            return
        simpul = self.kepala
        while simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        simpul.berikutnya = baru

    def cari(self, data):
        posisi = 0
        simpul = self.kepala
        while simpul is not None:
            if simpul.data == data:
                return posisi
            simpul = simpul.berikutnya
            posisi += 1
        return -1

    # ISI SENDIRI: metode sisip_akhir dan cari.
    # Empat spasi di depan def.

    def sisip_akhir(self, data):
        baru = Simpul(data)
        if self.kepala is None:
            self.kepala = baru
            return
        simpul = self.kepala
        while simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        simpul.berikutnya = baru

    def cari(self, data):
        posisi = 0
        simpul = self.kepala
        while simpul is not None:
            if simpul.data == data:
                return posisi
            simpul = simpul.berikutnya
            posisi += 1
        return -1

    # ISI SENDIRI: metode sisip_akhir dan cari.
    # Empat spasi di depan def.

    def sisip_akhir(self, data):
        baru = Simpul(data)
        if self.kepala is None:
            self.kepala = baru
            return
        simpul = self.kepala
        while simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        simpul.berikutnya = baru

    def cari(self, data):
        posisi = 0
        simpul = self.kepala
        while simpul is not None:
            if simpul.data == data:
                return posisi
            simpul = simpul.berikutnya
            posisi += 1
        return -1

    # ISI SENDIRI: metode sisip_akhir dan cari.
    # Empat spasi di depan def.

    def sisip_akhir(self, data):
        baru = Simpul(data)
        if self.kepala is None:
            self.kepala = baru
            return
        simpul = self.kepala
        while simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        simpul.berikutnya = baru

    def cari(self, data):
        posisi = 0
        simpul = self.kepala
        while simpul is not None:
            if simpul.data == data:
                return posisi
            simpul = simpul.berikutnya
            posisi += 1
        return -1

    # ISI SENDIRI: metode sisip_akhir dan cari.
    # Empat spasi di depan def.

    def sisip_akhir(self, data):
        baru = Simpul(data)
        if self.kepala is None:
            self.kepala = baru
            return
        simpul = self.kepala
        while simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        simpul.berikutnya = baru

    def cari(self, data):
        posisi = 0
        simpul = self.kepala
        while simpul is not None:
            if simpul.data == data:
                return posisi
            simpul = simpul.berikutnya
            posisi += 1
        return -1

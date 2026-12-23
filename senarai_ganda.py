# ISI SENDIRI: kelas SimpulGanda dan SenaraiBerantaiGanda
# dengan __init__, sisip_awal, sisip_akhir, __str__, tampil_mundur

class SimpulGanda:
    def __init__(self, data):
        self.data = data
        self.sebelum = None
        self.berikutnya = None


class SenaraiBerantaiGanda:
    def __init__(self):
        self.kepala = None

    def sisip_awal(self, data):
        baru = SimpulGanda(data)
        if self.kepala is not None:
            baru.berikutnya = self.kepala
            self.kepala.sebelum = baru
        self.kepala = baru

    def sisip_akhir(self, data):
        if self.kepala is None:
            self.sisip_awal(data)
            return
        baru = SimpulGanda(data)
        simpul = self.kepala
        while simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        simpul.berikutnya = baru
        baru.sebelum = simpul

    def __str__(self):
        teks = ""
        simpul = self.kepala
        while simpul is not None:
            teks += str(simpul.data) + " → "
            simpul = simpul.berikutnya
        return teks + "None"

    def tampil_mundur(self):
        teks = ""
        simpul = self.kepala
        while simpul is not None and simpul.berikutnya is not None:
            simpul = simpul.berikutnya
        while simpul is not None:
            teks += str(simpul.data) + " → "
            simpul = simpul.sebelum
        return teks + "None"

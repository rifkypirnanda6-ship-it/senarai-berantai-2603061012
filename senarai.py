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

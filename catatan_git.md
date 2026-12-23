# Catatan Pertemuan 13

1. Ke mana senarai_ganda.py saat pindah ke main di Langkah 3,
   dan mengapa berkas itu ada di main setelah Langkah 4?

2. Operasi apa yang lebih murah pada doubly linked list,
   dan apa harganya? Jawab dari pengalaman menulis senarai_ganda.py.

3. Apa gunanya satu operasi satu commit bila nanti ada metode yang salah?

# jawaban :

1. Berkas itu tidak hilang, tetapi tersimpan dalam commit di cabang ganda. 
Saat pindah ke main, Git menampilkan isi folder sesuai cabang main yang belum memiliki berkas tersebut. 
Setelah cabang ganda digabungkan dengan git merge, perubahannya masuk ke main sehingga berkasnya muncul.

2. Berjalan mundur lebih murah karena setiap simpul menyimpan petunjuk sebelum, seperti pada tampil_mundur. 
Menghapus simpul yang sudah diketahui juga lebih mudah karena simpul sebelumnya tidak perlu dicari. 
Harganya, setiap simpul butuh memori tambahan dan petunjuk sebelum harus ikut diperbarui saat menyisipkan data.

3. Kita bisa melacak di commit mana kesalahan mulai muncul karena tiap commit hanya berisi satu perubahan. 
Perbaikan bisa difokuskan pada bagian itu tanpa mengganggu metode lain. 
Contohnya, saat sisip_akhir dan cari sempat rusak, saya bisa mengambil kembali senarai.py dari commit sebelumnya.

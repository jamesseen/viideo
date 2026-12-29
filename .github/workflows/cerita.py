# lokasi, jam (0-24), dialog "Tokoh|kalimat". Tambah adegan di sini untuk memperpanjang.
VOICE={"Narator":8,"Bayu":6,"Ibu":1,"Sopir":9,"Rina":3,"BuKos":0}
def S(lok,jam,teks,jeda=15):return dict(lok=lok,jam=jam,jeda=jeda,dialog=[x.split("|") for x in teks.strip().split("\n")])
ADEGAN=[
S("jalan",5.5,"""Narator|Setiap kota menyimpan ribuan cerita.
Narator|Tapi sebelum sampai di sana, ada satu rumah yang harus ditinggalkan.""",25),
S("kamar",20,"""Narator|Ini Bayu. Dua puluh tahun. Besok, untuk pertama kalinya, ia merantau.
Bayu|Baju, ijazah, fotokopi KTP. Apa lagi yang kurang?
Bayu|Uangku cuma satu juta dua ratus. Ongkos, kos, makan. Cukup berapa lama?
Bayu|Katanya di kota, sekali makan saja bisa dua kali lipat harga di sini.
Ibu|Nak, belum tidur?
Bayu|Belum, Bu. Mataku tidak mau diajak kerja sama.
Ibu|Ini ada sedikit tambahan. Jangan ditolak.
Bayu|Itu uang arisan Ibu. Kalau Ibu butuh bagaimana?
Ibu|Ibu lebih butuh kamu makan teratur."""),
S("dapur",22,"""Ibu|Kamu ingat waktu kecil? Ditinggal ke pasar saja menangis.
Bayu|Sekarang juga rasanya mau menangis, Bu.
Ibu|Menangis boleh. Berhenti berusaha yang jangan.
Bayu|Kalau Ibu sakit, siapa yang antar ke puskesmas?
Ibu|Tetangga banyak. Kamu pikirkan dirimu dulu.
Bayu|Justru itu yang membuatku merasa egois."""),
S("terminal",6,"""Narator|Pagi datang lebih cepat daripada keberanian.
Sopir|Kota! Kota! Yang ke kota naik sekarang!
Ibu|Simpan uangmu di dua tempat. Jangan semua di dompet.
Bayu|Iya, Bu.
Ibu|Kalau ada orang terlalu baik, hati-hati.
Bayu|Kalau ada orang terlalu galak?
Ibu|Lebih hati-hati lagi.
Sopir|Mas, jadi berangkat tidak? Bus tidak bisa menunggu air mata.
Bayu|Jadi, Pak. Bu, aku pamit.""",12),
S("bus",10,"""Bayu|Sawahnya makin jarang. Berarti rumah sudah jauh.
Sopir|Pertama kali ke kota, Mas?
Bayu|Kelihatan sekali ya, Pak?
Sopir|Tas dipeluk begitu, semua orang juga tahu.
Bayu|Bapak dulu takut juga?
Sopir|Takut. Sekarang juga masih. Bedanya, saya sudah hafal jalannya.
Narator|Bayu mengeja nama kota itu dalam hati, seperti doa.""",15),
S("jalan",17,"""Bayu|Ramai sekali. Semua orang jalannya cepat.
Bayu|Gedungnya tinggi. Aku merasa kecil.
Rina|Mas, jangan berdiri di situ. Nanti terserempet motor.
Bayu|Maaf. Saya cari alamat ini.
Rina|Itu kos Bu Ratna. Ikut saja, aku tinggal di sana.
Bayu|Ibu bilang, hati-hati sama orang yang terlalu baik.
Rina|Tenang. Aku tidak baik-baik amat.""",20),
S("kos",19,"""BuKos|Kamarnya kecil, bayarnya di depan.
Bayu|Berapa sebulan, Bu?
BuKos|Delapan ratus ribu, belum listrik.
Bayu|Boleh setengah dulu? Saya belum dapat kerja.
BuKos|Semua yang datang bilang begitu.
Bayu|Saya beda, Bu. Saya benar-benar takut diusir.
BuKos|Dua minggu. Lewat itu, tas kamu yang pindah."""),
S("jalan",8,"""Narator|Hari kedua. Kota tidak menunggu orang yang bingung.
Bayu|Permisi, Pak. Apa di sini ada lowongan?
Sopir|Lowongan sabar banyak, Mas. Lowongan kerja, antre.
Bayu|Saya bisa apa saja. Angkat barang, cuci piring, jaga toko.
Sopir|Apa saja itu biasanya belum tahu mau jadi apa.
Bayu|Saya tahu, Pak. Saya mau jadi orang yang bisa kirim uang ke rumah.
Sopir|Kalau begitu, jangan menyerah di pintu pertama. Coba warung di ujung jalan.""",45),
S("jalan",13,"""Bayu|Tujuh tempat. Tujuh kali jawabannya sama.
Rina|Belum dapat?
Bayu|Semua minta pengalaman. Pengalaman dari mana kalau tidak diberi kesempatan?
Rina|Aku dulu dua bulan begitu.
Bayu|Aku tidak punya dua bulan. Aku cuma punya dua minggu.
Rina|Berarti besok kita berangkat lebih pagi.""",45),
S("dapur",19,"""Rina|Ini mi rebus. Satu telur dibagi dua.
Bayu|Aku sudah makan.
Rina|Perutmu tidak pandai bohong.
Bayu|Aku takut terbiasa dibantu, lalu tidak bisa membalas.
Rina|Balas nanti. Sekarang makan dulu.
BuKos|Kompornya dimatikan. Gas tidak tumbuh di pohon.""",20),
S("kamar",21,"""Narator|Di rumah, Ibu masih menyisakan satu piring di meja.
Ibu|Bodohnya Ibu. Anaknya sudah pergi, masih saja masak untuk dua orang.
Ibu|Semoga kamu dimudahkan, Nak.
Ibu|Semoga kalau susah, kamu tidak malu bercerita.""",40),
S("kos",23,"""Bayu|Halo, Bu. Sudah sampai. Kamarnya bagus sekali.
Ibu|Syukurlah. Sudah makan?
Bayu|Sudah, Bu. Kenyang.
Narator|Ia belum makan sejak siang.
Bayu|Dompetku. Dompetku tidak ada.
Narator|Bersambung. Episode berikutnya, besok.""",12),
]

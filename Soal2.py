#Memasukan Input Angka
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))
angka3 = float(input("Masukkan angka ketiga: "))

#Membandingkan angka
if angka1 > angka2 and angka1 > angka3:
    angka_terbesar = angka1
elif angka2 > angka1 and angka2 > angka3:
    angka_terbesar = angka2
else:
    angka_terbesar = angka3

# menampilkan nilai terbesar pada layar
print(f"Nilai terbesar adalah {angka_terbesar}")
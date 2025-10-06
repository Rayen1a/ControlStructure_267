# Minta pengguna memasukkan angka batas
n = int(input("Masukkan angka batas (n): "))

print(f"Bilangan ganjil hingga {n} adalah:")

# Iterasi melalui angka ganjil dari 1 hingga n dengan langkah 2
for i in range(1, n + 1, 2):
    print(i, end=" ")
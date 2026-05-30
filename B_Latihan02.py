print("--------- Program Pencarian Menggunakan Dictionary ---------")
print("--------- Rahmadi_552010125009 ---------")

data = {
    "A001": 80,
    "A002": 75,
    "A003": 90,
    "A004": 85
}

while True:
    try:
        # Input dari pengguna
        target = input("Masukkan data yang dicari: ").upper()

        # Validasi input
        if not target.startswith("A"):
            raise ValueError("Input harus diawali huruf A")

        # Proses pencarian
        if target in data:
            print("Nilai:", data[target])
        else:
            print("Data tidak ditemukan")

        # Keluar dari perulangan jika input valid
        break

    except ValueError as e:
        print("Terjadi ValueError:", e)
        print("Silakan masukkan input yang benar.\n")

    except Exception as e:
        print("Terjadi kesalahan:", e)
        print("Silakan coba lagi.\n")


# KOMPLEKSITAS WAKTU: O(1) karena pencarian dalam dictionary menggunakan hashing yang memungkinkan akses langsung ke nilai berdasarkan kunci.
#penjelasan:
#Program menggunakan dictionary untuk menyimpan data.
#User memasukkan kode yang ingin dicari.
#Program memvalidasi input menggunakan try-except.
#Jika input tidak diawali huruf A, maka muncul ValueError.
#Program akan meminta input ulang sampai benar.
#Operator in digunakan untuk mengecek apakah key ada dalam dictionary.
#Jika ditemukan, program menampilkan nilai dari key tersebut.
#Jika tidak ditemukan, program menampilkan pesan "Data tidak ditemukan".
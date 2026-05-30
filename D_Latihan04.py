print("======== Program Integrasi Modular + Dictionary ========")
print("======== Rahmadi_552010125009 ========")


def tambah_data(data):
    nim = input("Masukkan NIM: ")

    try:
        nilai = float(input("Masukkan Nilai: "))
        data[nim] = nilai
        print("Data berhasil ditambahkan.")
    except ValueError:
        print("Nilai harus berupa angka.")


def tampilkan_data(data):
    if data:
        print("\nData Mahasiswa:")
        for nim, nilai in data.items():
            print(f"NIM: {nim} | Nilai: {nilai}")
    else:
        print("Belum ada data.")


def cari_data(data):
    nim = input("Cari NIM: ")

    if nim in data:
        print("Nilai:", data[nim])
    else:
        print("Data tidak ditemukan.")


def jumlah_unik(data):
    unik = set(data.values())
    print("Nilai Unik:", unik)
    print("Jumlah nilai unik:", len(unik))


def main():
    data = {}

    while True:
        print("\nMenu:")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Cari Data")
        print("4. Jumlah Nilai Unik")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data(data)

        elif pilihan == "2":
            tampilkan_data(data)

        elif pilihan == "3":
            cari_data(data)

        elif pilihan == "4":
            jumlah_unik(data)

        elif pilihan == "5":
            print("Keluar dari program. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


main()

# Analisis kompleksitas:
# Operasi pencarian (lookup) pada dictionary memiliki kompleksitas
# rata-rata O(1) karena menggunakan hashing. Pada kasus terburuk,
# kompleksitas dapat menjadi O(n) jika terjadi banyak collision.

# Penjelasan Program:
# 1. tambah_data() -> menambahkan NIM dan nilai ke dictionary.
# 2. tampilkan_data() -> menampilkan seluruh data yang tersimpan.
# 3. cari_data() -> mencari nilai berdasarkan NIM.
# 4. jumlah_unik() -> menghitung jumlah nilai yang berbeda (unik).
# 5. main() -> menampilkan menu dan mengatur alur program.
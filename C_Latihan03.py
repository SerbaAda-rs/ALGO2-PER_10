print("========= Program Menghilangkan Duplikasi dengan Set =========")
print("========= Rahmadi_552010125009 =========")


data_set = [10, 10, 20, 20, 30, 40, 40, 50]

unik = set(data_set)
print("Data Awal:", data_set)
print("Data Unik:", unik)
print("Data Terurut:", sorted(unik))


# KOMPLEKSITAS WAKTU: O(n) karena harus memeriksa setiap elemen dalam list untuk menghilangkan duplikasi dan membuat set
# penjelasan singkat.

# Program ini menggunakan set untuk menghilangkan duplikasi dalam list data_set.
# Set adalah struktur data yang tidak mengizinkan duplikasi, sehingga ketika kita membuat set dari
# list, semua elemen yang duplikat akan dihapus secara otomatis.
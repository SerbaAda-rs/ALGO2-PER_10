print("-------- Program Pencarian List --------")
print("-------- Rahmadi_552010125009 ---------")



data = ["A001", "A002", "A003", "A004", "A005", "A006", "A007", "A008", "A009", "A010", "A011", "A012", "A013", "A014", "A015", "A016", "A017", "A018", "A019", "A020", "A021", "A022", "A023", "A024", "A025", "A026", "A027", "A028", "A029", "A030", "A031", "A032", "A033", "A034", "A035", "A036", "A037", "A038", "A039", "A040", "A041", "A042", "A043", "A044", "A045", "A046", "A047", "A048", "A049", "A050"]

target = input("Masukkan data yang ingin dicari: ").upper()
count = 0


#setatus data yang belum melakuan pencarian
found = False

for item in data:
    count += 1
    if item == target:
        found = True
        break

print("Data ditemukan:", found)
print("Jumlah langkah:", count)





# KOMPLEKSITAS WAKTU: O(n) karena kita harus memeriksa setiap elemen dalam list untuk menemukan data yang dicari.
#penjelasan:
#1. Program ini adalah program pencarian list yang mencari data dalam sebuah list.
#2. Program ini menggunakan perulangan for untuk mencari data dalam list.
#3. Program ini juga menghitung jumlah langkah yang diperlukan untuk menemukan data.
#4. Program ini juga menggunakan variabel found untuk menyimpan status apakah data ditemukan atau tidak.
#5. Program ini juga menggunakan variabel count untuk menghitung jumlah langkah yang diperlukan untuk menemukan data.
#6. Program ini juga menggunakan input untuk meminta data yang ingin dicari dari user.
#7. Program ini juga menggunakan print untuk menampilkan hasil pencarian dan jumlah langkah yang diperlukan untuk menemukan data.
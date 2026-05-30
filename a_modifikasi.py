print("-------- Program Pencarian List --------")
print("-------- Rahmadi_552010125009 ---------")

data = ["A001", "A002", "A003", "A004", "A005", "A006", "A007", "A008", "A009", "A010", "A011", "A012", "A013", "A014", "A015", "A016", "A017", "A018", "A019", "A020", "A021", "A022", "A023", "A024", "A025", "A026", "A027", "A028", "A029", "A030", "A031", "A032", "A033", "A034", "A035", "A036", "A037", "A038", "A039", "A040", "A041", "A042", "A043", "A044", "A045", "A046", "A047", "A048", "A049", "A050"]

while True:
    try:
        target = input("Masukkan data yang ingin dicari: ").upper()

        # Validasi input
        if not target.startswith("A"):
            raise ValueError("Input harus diawali huruf A")

        count = 0
        found = False

        for item in data:
            count += 1
            if item == target:
                found = True
                break

        print("Data ditemukan:", found)
        print("Jumlah langkah:", count)

        # keluar dari perulangan jika input valid
        break

    except ValueError as e:
        print("Terjadi ValueError:", e)

    except Exception as e:
        print("Terjadi kesalahan:", e)
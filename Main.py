



def menu_program():
    user_data = {}
    unique_ids = set()
    while True:
        print("1. Cari Data (Dictionary)")
        print("2. Input Unik (Unik)")
        print("3. Keluar")

        choice = input("Pilih: ")
        if choice == "1":
            key = input("Kunci: ")
            print(user_data.get(key, "Data tidak ditemukan"))

        elif choice == "2":
            new_id = input("Masukkan ID unik: ")
            if new_id in unique_ids:
                print("ID sudah ada, silakan coba lagi.")
            else:
                unique_ids.add(new_id)
                user_data[new_id] = "Data untuk " + new_id
                print("ID berhasil ditambahkan.")

        elif choice == "3":
                print("Keluar dari program.")
                break
        
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

menu_program()
saldo = 0

def tambah_pemasukan():
    global saldo
    try:
        jumlah_str = input("Masukkan jumlah pemasukan: ")
        jumlah = float(jumlah_str)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0")
            return
    except ValueError:
        print("Input tidak valid. Masukkan angka.")
        return

    saldo += jumlah
    print(f"Pemasukan sebesar {jumlah:.2f} berhasil ditambahkan. Saldo sekarang: {saldo:.2f}")

def tambah_pengeluaran():
    global saldo
    try:
        jumlah_str = input("Masukkan jumlah pengeluaran: ")
        jumlah = float(jumlah_str)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0")
            return
    except ValueError:
        print("Input tidak valid. Masukkan angka.")
        return

    if jumlah > saldo:
        print("Saldo tidak cukup.")
        return

    saldo -= jumlah
    print(f"Pengeluaran sebesar {jumlah:.2f} berhasil dikurangkan. Saldo sekarang: {saldo:.2f}")

def lihat_saldo():
    global saldo
    print(f"Saldo saat ini: Rp{saldo:,.2f}")

def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")
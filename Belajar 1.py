

#Aplikasi kasir sederhana


#dict punya keys & value yang dapat digabungkan menjadi item, dapat digunakan sebagai indeks
daftarMenu = {
    "Nasi Goreng":{
        "harga": 15000, 
        "stok": 3
    },
    "Mie Goreng":{
        "harga": 10000, 
        "stok": 5
    },
    "Ayam Bakar":{
        "harga": 20000, 
        "stok": 2
    },
    "Es Teh":{
        "harga": 5000, 
        "stok": 10
    },
    "Air Putih":{
        "harga": 2000, 
        "stok": 10
    }
}

pekerjaanPelanggan = {
    "PNS": {
        "diskon": 0.05
    },
    "Swasta": {
        "diskon": 0.1
    },
    "Wiraswasta": {
        "diskon": 0.15
    },
    "Siswa/Mahasiswa": {
        "diskon": 0.2
    }
}


def validasiInput(pesan, tipeData):
    while True:
        try:
            inputan = tipeData(input(pesan))
            return inputan
        except ValueError:
            print("Input tidak valid")

print("Selamat datang di aplikasi kasir sederhana")

print("========================================")
print("\nDaftar Menu:")

for nomor, (namaMenu,dataMenu) in enumerate(daftarMenu.items(), 1):
    print(f"{nomor}. {namaMenu}: Rp {dataMenu['harga']}")

listMenu = list(daftarMenu.keys())

daftarPesanan = {}
totalJumlahPesanan = 0
while True:
    pesanan = validasiInput("\nMasukkan nomor menu yang ingin dipesan: \n", int)
    if 1 <= pesanan <= len(daftarMenu):
        menuPilihan = listMenu[pesanan-1]
    
    #ambil data stok dan harga
    stokMenu = daftarMenu[menuPilihan]['stok']
    hargaMenu = daftarMenu[menuPilihan]['harga']

    #validasi jumlah pesanan
    while True:
        jumlahPesanan = validasiInput(f"Jumlah {menuPilihan} yang ingin dipesan: \n", int)
        if jumlahPesanan <= stokMenu:
            break
        else:
            print(f"Stok {menuPilihan} tidak mencukupi (Stok tersedia: {stokMenu})")

    #cek apakah menu sudah ada di daftar pesanan
    if menuPilihan in daftarPesanan:
        daftarPesanan[menuPilihan]['jumlah'] += jumlahPesanan
    else:
        daftarPesanan[menuPilihan] = {
            "jumlah": jumlahPesanan, 
            "harga": hargaMenu
        }

    #kurangi stok
    daftarMenu[menuPilihan]['stok'] -= jumlahPesanan

    #tanya apakah ingin menambah pesanan lagi
    tambahLagi = input("Apakah ingin menambah pesanan lagi? (y/n): ")
    if tambahLagi == "n":
        break


#inisialisasi total harga
totalHarga = 0

#tampilkan daftar pesanan
print("\nDaftar Pesanan:")
for nomor, (namaMenu, dataMenu) in enumerate(daftarPesanan.items(), 1):
    print(f"{nomor}. {namaMenu}: {dataMenu['jumlah']} x Rp {dataMenu['harga']} = Rp {dataMenu['jumlah'] * dataMenu['harga']}")
    totalHarga += dataMenu['jumlah'] * dataMenu['harga']


print(f"\nTotal Harga: Rp {totalHarga}")

#cek status pelanggan

statusMember = input("\nApakah anda member? (y/n): ")
print("\n========================================")
if statusMember == "y":
    print("Selamat! Anda mendapatkan diskon 10%")
    totalHarga -= totalHarga * 0.1
    print(f"Total Harga Setelah Diskon: Rp {totalHarga}")
else:
    print(f"Total Harga Setelah Diskon: Rp {totalHarga}")



#cek pekerjaan pelanggan
listPekerjaan = list(pekerjaanPelanggan.keys())

print(f"Daftar Pekerjaan:")
for nomor, pekerjaan in enumerate(listPekerjaan, 1):
    print(f"{nomor}. {pekerjaan}")

while True:
    indeksPekerjaan = validasiInput("Masukkan pekerjaan anda: ", int)

    if 1 <= indeksPekerjaan <= len(listPekerjaan)+1:
        diskonPekerjaan = pekerjaanPelanggan[listPekerjaan[indeksPekerjaan-1]]['diskon']
        totalHarga -= totalHarga * diskonPekerjaan
        print(f"Total Harga Setelah Diskon: Rp {totalHarga}")
        break
    else:
        print("Pekerjaan tidak valid")

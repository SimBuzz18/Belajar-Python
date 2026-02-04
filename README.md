# Belajar Python Dasar - Aplikasi Kasir Sederhana

Repository ini berisi kode latihan membuat aplikasi kasir sederhana menggunakan Python. Fokus pembelajaran hari ini adalah pemahaman struktur data dan control flow.

## 📚 Topik Pembelajaran

### 1. Looping dengan `enumerate()`
Fungsi `enumerate()` digunakan untuk mendapatkan indeks (nomor urut) dan nilai sekaligus dalam loop, membuat kode lebih bersih daripada menggunakan `range(len(...))`.

```python
# Contoh
menu = ["Nasi", "Mie"]
for nomor, item in enumerate(menu, 1):
    print(f"{nomor}. {item}")
# Output:
# 1. Nasi
# 2. Mie
```

### 2. Struktur Data Utama

| Tipe Data | Simbol | Sifat | Analogi |
| :--- | :---: | :--- | :--- |
| **List** | `[]` | Mutable (Bisa diubah), Terurut | Keranjang Belanja |
| **Tuple** | `()` | Immutable (Tetap), Terurut | Prasasti Batu |
| **Dictionary** | `{}` | Mutable, Key-Value Pair | Kamus / Buku Telp |

### 3. Nested Dictionary (Dictionary Bersarang)
Menggunakan dictionary di dalam dictionary untuk menyimpan data yang lebih kompleks.
```python
daftarMenu = {
    "Nasi Goreng": {
        "harga": 15000,
        "stok": 10
    }
}
# Cara akses: daftarMenu["Nasi Goreng"]["harga"]
```

### 4. Logika Aplikasi Kasir
- **Validasi Input**: Memastikan user hanya memasukkan angka yang valid.
- **Update Dictionary**: Menambah item ke keranjang belanja (`dict`) dengan mengecek apakah item sudah ada sebelumnya.
- **Manajemen Stok**: Mengurangi stok real-time saat pesanan ditambahkan.
- **Sistem Diskon**: Penerapan diskon bertingkat (Member + Profesi).

---
*Dibuat sebagai bagian dari sesi mentoring Python.*

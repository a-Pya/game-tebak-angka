
# Game Tebak Angka

## 1. Deskripsi Program

Game Tebak Angka merupakan permainan sederhana berbasis terminal yang dikembangkan menggunakan bahasa pemrograman Python. Permainan ini mengajak pemain untuk menebak angka rahasia yang dipilih secara acak oleh komputer dalam rentang 1 sampai 15.

Pemain diberikan tiga kesempatan untuk menebak angka yang benar. Selama permainan berlangsung, program akan memberikan petunjuk apabila tebakan terlalu besar atau terlalu kecil. Program juga dilengkapi dengan validasi input, penanganan kesalahan masukan, serta fitur bermain kembali agar pemain dapat memulai ronde baru tanpa menjalankan ulang program.

Proyek ini dikembangkan sebagai penerapan dasar pemrograman Python sekaligus praktik penggunaan Version Control System (VCS) melalui Git dan GitHub dalam proses pengembangan dan pengelolaan proyek.

## 2. Fitur Utama

Program Game Tebak Angka memiliki beberapa fitur berikut:

- **Random Number:** Menghasilkan angka rahasia secara acak dari 1 sampai 15.
- **Limited Attempts:** Memberikan tiga kesempatan kepada pemain untuk menebak angka.
- **Guessing Hint:** Memberikan petunjuk apabila tebakan terlalu besar atau terlalu kecil.
- **Input Validation:** Memastikan angka yang dimasukkan berada dalam rentang 1 sampai 15.
- **Error Handling:** Menangani masukan yang bukan berupa angka agar program tidak langsung berhenti karena kesalahan input.
- **Play Again:** Memungkinkan pemain memulai permainan baru tanpa menjalankan program dari awal.
- **Game Over:** Menampilkan pesan ketika seluruh kesempatan habis beserta angka rahasia.

## 3. Panduan Instalasi

### Persyaratan

Sebelum menjalankan program, pastikan perangkat sudah memiliki:

- Python 3.
- Git untuk mengunduh repository melalui terminal.

Program menggunakan modul `random` bawaan Python sehingga tidak memerlukan instalasi library tambahan.

### Mengunduh Repository

Buka Command Prompt (CMD), kemudian jalankan:

```cmd
git clone https://github.com/a-Pya/game-tebak-angka.git
```

Masuk ke folder proyek:

```cmd
cd game-tebak-angka
```

### Memeriksa Instalasi Python

Jalankan perintah berikut:

```cmd
python --version
```

Jika versi Python muncul, berarti Python sudah tersedia dan dapat digunakan.

## 4. Panduan Menjalankan Program

Setelah berada di dalam folder proyek, jalankan:

```cmd
python main.py
```

Program akan menampilkan halaman awal permainan dan meminta pemain memasukkan tebakan.

### Cara Bermain

1. Komputer memilih angka rahasia secara acak dari 1 sampai 15.
2. Pemain memasukkan angka sebagai tebakan.
3. Pemain memiliki maksimal tiga kesempatan.
4. Jika tebakan terlalu kecil, program memberikan petunjuk bahwa angka rahasia lebih besar.
5. Jika tebakan terlalu besar, program memberikan petunjuk bahwa angka rahasia lebih kecil.
6. Jika tebakan benar, pemain dinyatakan berhasil.
7. Jika seluruh kesempatan habis, program menampilkan pesan Game Over dan angka rahasia.
8. Setelah permainan selesai, pemain dapat memilih untuk bermain kembali atau berhenti.

Masukan yang bukan angka atau berada di luar rentang 1 sampai 15 akan diminta kembali tanpa mengurangi kesempatan pemain.

## 5. Dokumentasi Teknis

### A. Flowchart

Flowchart berikut menggambarkan alur kerja Game Tebak Angka:

```mermaid
flowchart TD
    A([Mulai]) --> B[Komputer memilih angka acak 1-15]
    B --> C[Kesempatan = 3]
    C --> D[/Pemain memasukkan tebakan/]
    D --> E{Input berupa angka?}
    E -- Tidak --> F[Tampilkan pesan input tidak valid]
    F --> D
    E -- Ya --> G{Angka dalam rentang 1-15?}
    G -- Tidak --> H[Tampilkan pesan rentang angka]
    H --> D
    G -- Ya --> I{Tebakan benar?}
    I -- Ya --> J[Tampilkan pesan kemenangan]
    I -- Tidak --> K[Kurangi kesempatan]
    K --> L{Kesempatan masih tersedia?}
    L -- Ya --> M[Tampilkan petunjuk angka]
    M --> D
    L -- Tidak --> N[Tampilkan Game Over dan angka rahasia]
    J --> O{Bermain lagi?}
    N --> O
    O -- Ya --> B
    O -- Tidak --> P[Tampilkan pesan terima kasih]
    P --> Q([Selesai])
```

### B. Penjelasan Teknis

Program menggunakan beberapa konsep dasar Python berikut:

| Konsep | Fungsi |
|---|---|
| `import random` | Mengimpor modul untuk menghasilkan angka acak. |
| `random.randint()` | Memilih angka rahasia dari rentang 1 sampai 15. |
| `while` | Mengatur pengulangan permainan dan kesempatan menebak. |
| `if-else` | Memeriksa kondisi tebakan pemain. |
| `try-except` | Menangani kesalahan ketika pemain memasukkan data selain angka. |
| `continue` | Mengulang proses input ketika masukan tidak valid. |
| `break` | Menghentikan perulangan ketika kondisi tertentu terpenuhi. |
| `input()` | Menerima masukan dari pemain. |
| `print()` | Menampilkan informasi dan hasil permainan. |

## 6. Struktur Repository

Struktur file proyek adalah sebagai berikut:

```text
game-tebak-angka/
│
├── main.py
├── README.md
└── .gitignore
```

Keterangan:

- `main.py`: File utama yang berisi kode program Game Tebak Angka.
- `README.md`: Dokumentasi proyek.
- `.gitignore`: Mengatur file atau folder yang tidak perlu dilacak oleh Git.

## 7. Daftar Kontributor

| Nama | NIM | Peran | Akun GitHub |
|---|---|---|---|
| Hanna Apphia Asyel | 260211060055 | Project Maintainer & Developer | [@a-Pya](https://github.com/a-Pya) |

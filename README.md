# Data Nilai Akhir Siswa

Program sederhana berbasis Python untuk mengelola data nilai akhir siswa kelas XII.

Project ini dibuat sebagai latihan penerapan konsep Python dasar, khususnya penggunaan **list, dictionary, function, conditional statement, looping, input validation**, dan operasi **CRUD (Create, Read, Update, Delete)**.

## Deskripsi Project

Program ini menggunakan dataset **Data Nilai Akhir Siswa** dari 4 kelas:

- XII IPA 1
- XII IPA 2
- XII IPS 1
- XII IPS 2

Setiap data siswa memiliki informasi:

- NIS
- Nama
- Jenis Kelamin
- Kelas
- Nilai Akhir

**NIS digunakan sebagai Primary Key** untuk mengidentifikasi setiap siswa dan divalidasi agar tidak terjadi duplikasi data.

## Fitur Program

### 1. Report Data Siswa

Program menyediakan fitur untuk melihat dan mencari data siswa:

- Menampilkan seluruh data siswa
- Mencari siswa berdasarkan NIS
- Mencari siswa berdasarkan nama
- Menampilkan data siswa yang lulus

Pencarian berdasarkan nama dapat digunakan untuk mencari nama depan maupun nama belakang.

### 2. Tambah Data Siswa

Pengguna dapat menambahkan data siswa baru dengan memasukkan:

- NIS
- Nama
- Jenis Kelamin
- Kelas
- Nilai Akhir

Sebelum data disimpan, program melakukan validasi input dan meminta konfirmasi pengguna.

NIS yang sudah terdapat di dalam dataset tidak dapat digunakan kembali.

### 3. Update Data Siswa

Pengguna dapat mencari siswa berdasarkan NIS dan mengubah salah satu data berikut:

- Nama
- Jenis Kelamin
- Kelas
- Nilai Akhir

Data siswa akan ditampilkan terlebih dahulu sebelum pengguna melakukan konfirmasi penyimpanan.

### 4. Delete Data Siswa

Pengguna dapat menghapus data siswa berdasarkan NIS.

Sebelum data dihapus, data siswa akan ditampilkan dan program meminta konfirmasi pengguna.

## Sistem Penilaian

Nilai akhir digunakan untuk menentukan predikat dan status siswa.

| Nilai Akhir | Predikat | Status |
|---|---|---|
| 85 - 100 | A | Lulus |
| 75 - 84 | B | Lulus |
| 60 - 74 | C | Remedial |
| 0 - 59 | D | Tidak Lulus |

## Validasi Input

Program memiliki beberapa validasi untuk menjaga data yang dimasukkan sesuai dengan format yang ditentukan.

### NIS

Format NIS:

```S + 3 digit angka```

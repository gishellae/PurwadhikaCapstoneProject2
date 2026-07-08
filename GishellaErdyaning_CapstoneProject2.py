#DATA NILAI AKHIR SISWA KELAS XII
#===========================
#author: Gishella Erdyaning
#created date: 2026/07/05
#===========================

data_siswa = [
    {"NIS": "S001", "Nama": "Andi Pratama", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 1", "Nilai Akhir": 88},
    {"NIS": "S002", "Nama": "Budi Santoso", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 1", "Nilai Akhir": 76},
    {"NIS": "S003", "Nama": "Citra Lestari", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPA 1", "Nilai Akhir": 91},
    {"NIS": "S004", "Nama": "Dimas Saputra", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 1", "Nilai Akhir": 69},
    {"NIS": "S005", "Nama": "Eka Putri", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPA 1", "Nilai Akhir": 84},
    {"NIS": "S006", "Nama": "Fajar Nugroho", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 1", "Nilai Akhir": 95},
    {"NIS": "S007", "Nama": "Gina Maharani", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPA 2", "Nilai Akhir": 73},
    {"NIS": "S008", "Nama": "Hendra Wijaya", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 2", "Nilai Akhir": 81},
    {"NIS": "S009", "Nama": "Indah Permatasari", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPA 2", "Nilai Akhir": 67},
    {"NIS": "S010", "Nama": "Joko Susilo", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 2", "Nilai Akhir": 89},
    {"NIS": "S011", "Nama": "Karin Amelia", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPA 2", "Nilai Akhir": 93},
    {"NIS": "S012", "Nama": "Lukman Hakim", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPA 2", "Nilai Akhir": 78},
    {"NIS": "S013", "Nama": "Maya Sari", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 1", "Nilai Akhir": 82},
    {"NIS": "S014", "Nama": "Nanda Saputri", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 1", "Nilai Akhir": 75},
    {"NIS": "S015", "Nama": "Oki Prasetyo", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPS 1", "Nilai Akhir": 64},
    {"NIS": "S016", "Nama": "Putri Ayu", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 1", "Nilai Akhir": 90},
    {"NIS": "S017", "Nama": "Rizky Firmansyah", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPS 1", "Nilai Akhir": 86},
    {"NIS": "S018", "Nama": "Safitri Aulia", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 1", "Nilai Akhir": 71},
    {"NIS": "S019", "Nama": "Tegar Ramadhan", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPS 2", "Nilai Akhir": 79},
    {"NIS": "S020", "Nama": "Ulfa Nabila", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 2", "Nilai Akhir": 94},
    {"NIS": "S021", "Nama": "Vino Kurniawan", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPS 2", "Nilai Akhir": 66},
    {"NIS": "S022", "Nama": "Wulan Safitri", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 2", "Nilai Akhir": 87},
    {"NIS": "S023", "Nama": "Yoga Pratama", "Jenis Kelamin": "Laki-laki", "Kelas": "XII IPS 2", "Nilai Akhir": 57},
    {"NIS": "S024", "Nama": "Zahra Khairunnisa", "Jenis Kelamin": "Perempuan", "Kelas": "XII IPS 2", "Nilai Akhir": 92},
]

#function untuk dapat predikat dan status kelulusan
def predikat_status(nilai):
    if nilai >= 85:
        return "A", "Lulus"
    elif nilai >= 75 and nilai < 85:
        return "B", "Lulus"
    elif nilai >= 60 and nilai < 75:
        return "C", "Remedial"
    else:
        return "D", "Tidak Lulus"

#function input dan validasi Nama
def input_nama():
    while True:
        nama = input("Nama: ").strip().title()
        if nama == "":
            print("Nama tidak boleh kosong.")
        elif nama.replace(" ", "").isalpha() == False:
            print("Nama tidak boleh mengandung angka.")
        else:
            return nama

#function input dan validasi NIS
def input_nis():
    while True:
        nis = input("Input NIS: ").strip().upper()
        if len(nis) != 4 or nis[0] != "S" or not nis[1:].isnumeric():
            print("Format NIS harus diawali huruf S diikuti 3 digit angka.")
            continue
        return nis
    
#function input dan validasi Jenis Kelamin
def input_jenis_kelamin():
    while True:
        jk = input("Jenis Kelamin (L/P): ").strip().upper()
        if jk == "L":
            return "Laki-laki"
        elif jk == "P":
            return "Perempuan"
        print("Masukkan hanya L atau P.")

#function input dan validasi Kelas
def input_kelas():
    while True:
        print("==== Opsi Kelas ====")
        print("1. XII IPA 1")
        print("2. XII IPA 2")
        print("3. XII IPS 1")
        print("4. XII IPS 2")
        print("=" * 20)
        kelas = input("Pilih Kelas: ")

        if kelas == "1":
            return "XII IPA 1"
        elif kelas == "2":
            return "XII IPA 2"
        elif kelas == "3":
            return "XII IPS 1"
        elif kelas == "4":
            return "XII IPS 2"
        print("Input kelas tidak valid")

#function input dan validasi nilai
def input_nilai():
    while True:
        nilai = input("Nilai Akhir: ")
        if not nilai.isnumeric():
            print("Nilai tidak boleh huruf.")
            continue
        nilai = int(nilai) #ubah data type menjadi int
        if nilai < 0 or nilai > 100:
            print("Nilai yang anda masukkan diluar range. Mohon masukkan angka 0-100")
            continue
        return nilai

#function untuk konfirmasi
def konfirmasi(Y_N):
    while True:
        pilihan = input(Y_N).strip().upper()
        if pilihan == "Y":
            return True
        elif pilihan == "N":
            return False
        print("Masukkan hanya Y atau N.")

#function header table data siswa
def print_nama_field():
    print("=" * 112)
    print(f'{"NIS":<10}{"Nama":<28}{"Jenis Kelamin":<18}{"Kelas":<12}{"Nilai Akhir":>15}{"Predikat":>13}{"Status":>15}')
    print("=" * 112)

#print_nama_field()

#function untuk menampilkan data
def print_all_data(siswa):
    predikat, status = predikat_status(siswa["Nilai Akhir"])
    print(
        f'{siswa["NIS"]:<10}'
        f'{siswa["Nama"]:28}'
        f'{siswa["Jenis Kelamin"]:<18}'
        f'{siswa["Kelas"]:<12}'
        f'{siswa["Nilai Akhir"]:>15}'
        f'{predikat:>13}'
        f'{status:>15}'
    )

#function submenu Display Semua Data Siswa
def show_all_data_siswa(data):
    if len(data) == 0:
        print("Data siswa tidak ditemukan.")
        return
    print_nama_field()
    for siswa in data:
        print_all_data(siswa)
    print("=" * 112)

#function submenu Search by NIS
def search_nis():
    nis = input_nis()
    print_nama_field()  #show data jika NIS ditemukan
    for siswa in data_siswa:
        #print(nis)
        #print(siswa["NIS"])
        if siswa["NIS"] == nis:
            #print("ada")
            #print(siswa)
            print_all_data(siswa)
            print("=" * 112)
            return
    print("=" * 112)
    print("NIS "f'{nis}'" tidak ditemukan.")

#function submenu Search by Nama
def search_nama():
    nama_siswa = input_nama().upper()
    print_nama_field()
    
    #show data jika nama depan / nama belakang ditemukan
    found_siswa = False
    for siswa in data_siswa:
        if nama_siswa in siswa["Nama"].upper():
            print_all_data(siswa)
            found_siswa = True
    print("=" * 112)

    if not found_siswa:
        print("Tidak ada siswa bernama "f'{nama_siswa.title()}'".")

#function submenu Report Data Siswa Lulus
def data_lulus():
    print_nama_field()
    for siswa in data_siswa:
        if siswa["Nilai Akhir"] >= 75:
            print_all_data(siswa)
    print("=" * 112)

#function menu Report Data Siswa
def menu_report_data_siswa():
    while True:
        print("\n========= REPORT DATA SISWA =========")
        print("1. Display Semua Data Siswa")
        print("2. Search by NIS")
        print("3. Search by Nama")
        print("4. Report Data Siswa Lulus")
        print("5. Kembali ke Menu Utama")
        opsi = input("Pilih Menu: ")
        
        if opsi == "1":
            show_all_data_siswa(data_siswa)
        elif opsi == "2":
            search_nis()
        elif opsi == "3":
            search_nama()
        elif opsi == "4":
            data_lulus()
        elif opsi == "5":
            break
        else:
            print("Menu tidak tersedia. Silahkan pilih dari menu yang ada.")

#function untuk cek data baru yang akan disimpan
def show_data(siswa):
    print()
    print("-"*55)
    print(f'NIS           : {siswa["NIS"]}')
    print(f'Nama          : {siswa["Nama"]}')
    print(f'Jenis Kelamin : {siswa["Jenis Kelamin"]}')
    print(f'Kelas         : {siswa["Kelas"]}')
    print(f'Nilai Akhir   : {siswa["Nilai Akhir"]}')
    print("-"*55)
    print()

#function submenu Tambah Data Siswa
def add_siswa():
    #validasi format NIS dan cek duplikat
    while True:
        nis = input_nis()
        for siswa in data_siswa:
            if siswa["NIS"] == nis:
                print("NIS sudah ada.")
                break
        else:
            break
    
    nama = input_nama()
    jk = input_jenis_kelamin()
    kelas = input_kelas()
    nilai = input_nilai()
    siswa_baru = {"NIS": nis, "Nama": nama,"Jenis Kelamin": jk, "Kelas": kelas, "Nilai Akhir": nilai}
    
    #validasi Simpan Data Y/N
    show_data(siswa_baru) #untuk validasi input dataset yang akan ditambah
    if konfirmasi("Simpan? (Y/N): "):
        data_siswa.append(siswa_baru)
        print("Data berhasil ditambahkan.")
    else:
        print("Data tidak tersimpan.")

#function menu Tambah Data Siswa
def menu_tambah_data_siswa():
    while True:
        print("\n========= TAMBAH DATA SISWA =========")
        print("1. Tambah Data Siswa")
        print("2. Kembali ke Menu Utama")
        opsi = input("Pilih Menu: ")
        
        if opsi == "1":
            add_siswa()
        elif opsi == "2":
            break
        else:
            print("Menu tidak tersedia. Silahkan pilih dari menu yang ada.")

#function submenu Update Data Siswa
def update_siswa():
    #validasi format NIS
    nis = input_nis()
    found_nis = False

    for siswa in data_siswa:
        if siswa["NIS"] == nis:
            show_data(siswa)

            print("Pilih Kolom yang akan diupdate:")
            print("1. Nama")
            print("2. Jenis Kelamin")
            print("3. Kelas")
            print("4. Nilai")
            opsi = input("Pilih: ")

            #update Nama
            if opsi == "1":
                new_nama = input_nama()
                show_data({"NIS": siswa["NIS"], "Nama": new_nama, "Jenis Kelamin": siswa["Jenis Kelamin"], "Kelas": siswa["Kelas"], "Nilai Akhir": siswa["Nilai Akhir"]})

            #update Jenis Kelamin
            elif opsi == "2":
                new_jenis_kelamin = input_jenis_kelamin()
                show_data({"NIS": siswa["NIS"], "Nama": siswa["Nama"], "Jenis Kelamin": new_jenis_kelamin, "Kelas": siswa["Kelas"], "Nilai Akhir": siswa["Nilai Akhir"]})

            #update Kelas
            elif opsi == "3":
                new_kelas = input_kelas()
                show_data({"NIS": siswa["NIS"], "Nama": siswa["Nama"], "Jenis Kelamin": siswa["Jenis Kelamin"], "Kelas": new_kelas, "Nilai Akhir": siswa["Nilai Akhir"]})

            #update Nilai
            elif opsi == "4":
                new_nilai_akhir = input_nilai()
                show_data({"NIS": siswa["NIS"], "Nama": siswa["Nama"], "Jenis Kelamin": siswa["Jenis Kelamin"], "Kelas": siswa["Kelas"], "Nilai Akhir": new_nilai_akhir})
            
            else:
                print("Pilihan tidak tersedia.")
                return

            #validasi Simpan Data Y/N
            if konfirmasi("Simpan? (Y/N): "):
                if opsi == "1":
                    siswa["Nama"] = new_nama
                elif opsi == "2":
                    siswa["Jenis Kelamin"] = new_jenis_kelamin
                elif opsi == "3":
                    siswa["Kelas"] = new_kelas
                elif opsi == "4":
                    siswa["Nilai Akhir"] = new_nilai_akhir
                print("Data berhasil diupdate.")
            else:
                print("Data tidak tersimpan.")

            found_nis = True
        
    if found_nis == False:
        print("Data Siswa dengan NIS "f'{nis}'" tidak ditemukan.")

#function menu Update Data Siswa
def menu_update_data_siswa():
    while True:
        print("\n========= UPDATE DATA SISWA =========")
        print("1. Update Data Siswa")
        print("2. Kembali ke Menu Utama")
        opsi = input("Pilih Menu: ")
        
        if opsi == "1":
            update_siswa()
        elif opsi == "2":
            break
        else:
            print("Menu tidak tersedia. Silahkan pilih dari menu yang ada.")

#function submenu Delete Data Siswa
def delete_siswa():
    nis = input_nis()
    found_nis = False
    
    for siswa in data_siswa:
        if siswa["NIS"] == nis:
            show_data(siswa)

            #validasi hapus data Y/N
            if konfirmasi("Hapus? (Y/N): "):
                data_siswa.remove(siswa)
                print("Data berhasil dihapus.")
            else:
                print("Data batal dihapus.")

            found_nis = True

    if found_nis == False:
        print("Data tidak ditemukan.")

#function menu Delete Data Siswa
def menu_delete_data_siswa():
    while True:
        print("\n========= DELETE DATA SISWA =========")
        print("1. Delete Data Siswa")
        print("2. Kembali ke Menu Utama")
        opsi = input("Pilih Menu: ")
        
        if opsi == "1":
            delete_siswa()
        elif opsi == "2":
            break
        else:
            print("Menu tidak tersedia. Silahkan pilih dari menu yang ada.")

#function MENU UTAMA
def menu_utama():
    while True:
        print("\n========= MENU UTAMA =========")
        print("1. Report Data Siswa")
        print("2. Tambah Data Siswa")
        print("3. Update Data Siswa")
        print("4. Delete Data Siswa")
        print("5. Keluar")
        opsi = input("Pilih Menu: ")
        
        if opsi == "1":
            menu_report_data_siswa()
        elif opsi == "2":
            menu_tambah_data_siswa()
        elif opsi == "3":
            menu_update_data_siswa()
        elif opsi == "4":
            menu_delete_data_siswa()
        elif opsi == "5":
            break
        else:
            print("Menu tidak tersedia. Silahkan pilih dari menu yang ada.")

if __name__ == "__main__":
    menu_utama()
    #show_all_data_siswa(data_siswa)
    #search_nis()
    #search_nama()
    #data_lulus()
    #menu_report_data_siswa()
    #add_siswa()
    #menu_tambah_data_siswa()
    #update_siswa()
    #menu_update_data_siswa()
    #delete_siswa()
    #menu_delete_data_siswa()
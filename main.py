import modul_nilai

def input_nilai_valid(pesan):
    while True:
        try:
            nilai = float(input(pesan))
            if 0 <= nilai <= 100:
                return nilai
            else:
                print("Error: Nilai harus berada di rentang 0 sampai 100!")
        except ValueError:
            print("Error: Input tidak valid! Harap masukkan angka.")

def main():
    print("=== Program Pengelolaan Nilai Mahasiswa ===")
    
    # Validasi input nama agar tidak kosong atau hanya spasi
    while True:
        nama = input("Masukkan Nama Mahasiswa: ").strip()
        if nama and not nama.isdigit():
            break
        print("Error: Nama tidak boleh kosong atau berupa angka saja!")

    # Input nilai dengan penanganan error
    nilai_tugas = input_nilai_valid("Masukkan Nilai Tugas (0-100): ")
    nilai_ujian = input_nilai_valid("Masukkan Nilai Ujian (0-100): ")

    # Memanggil fungsi dari modul
    nilai_akhir = modul_nilai.hitung_nilai_akhir(nilai_tugas, nilai_ujian)
    grade = modul_nilai.tentukan_grade(nilai_akhir)

    # Menampilkan hasil
    print("\n--- Hasil Perhitungan ---")
    print(f"Nama Mahasiswa : {nama}")
    print(f"Nilai Akhir    : {nilai_akhir}")
    print(f"Grade          : {grade}")

    # Menyimpan hasil ke file
    modul_nilai.simpan_ke_file(nama, nilai_tugas, nilai_ujian, nilai_akhir, grade)
    print("\nData berhasil disimpan ke dalam file 'hasil_nilai.txt'!")

if __name__ == "__main__":
    main()
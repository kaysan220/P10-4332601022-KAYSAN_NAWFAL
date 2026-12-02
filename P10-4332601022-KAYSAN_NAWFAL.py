# Nama lengkap : Kaysan Nawfal
# NIM : 43326001022
# Kelas : RKS 1A Pagi
# Mata kuliah : Algoritma dan Pemrograman



import hashlib
import os
    
# Fungsi menampilkan daftar port
def cek_ports():
    ports = baca_ports_file()
    
    if len(ports) == 0:
        print("Belum ada port untuk dicek.")
    else:
        print("Daftar port yang tersedia:")
        for port in ports:
            print("-", port)
        
# Fungsi menampilkan hash SHA-256
def tampilan_hash():
    nama_berkas = input("Masukkan nama berkas : ").strip()
    
    if not nama_berkas:
        print("Nama berkas tidak boleh kosong.")
        return
    
    if not os.path.isfile(nama_berkas):
        print(f"Berkas '{nama_berkas}' tidak ditemukan.")
        return
    
    try:
        hasil_hash = hitung_hash(nama_berkas)
        print(f"Hash SHA-256 dari '{nama_berkas}': {hasil_hash}")
        
    except OSError as error:
        print(f"Gagal memproses berkas: {error}")
    

# Fungsi menampilkan integritas berkas
def cek_integritas_berkas():
    nama_berkas = input("Masukkan nama berkas : ").strip()
    
    if not nama_berkas:
        print("Nama berkas tidak boleh kosong.")
        return
    
    if not os.path.isfile(nama_berkas):
        print(f"Berkas '{nama_berkas}' tidak ditemukan.")
        return
    
    try:
        hash_sekarang = hitung_hash(nama_berkas)
        
        nama_baseline = "baseline-" + os.path.basename(nama_berkas)
        
        if not os.path.exists(nama_baseline):
            with open(nama_baseline, "w") as baseline_file:
                baseline_file.write(hash_sekarang)
                
            print(f"Baseline hash untuk '{nama_berkas}' telah dibuat.")
            
        else:
            with open(nama_baseline, "r") as baseline_file:
                hash_awal = baseline_file.read().strip()
                
                if not hash_awal:
                    print("Baseline kosong atau tidak valid")
                    return
                
            if hash_sekarang == hash_awal:
                print("Aman: ", nama_berkas, "tidak diubah.")
            else:
                print("Peringatan: ", nama_berkas, "telah diubah.")
                
    except OSError as error:
        print(f"Gagal memproses berkas: {error}")


# Soal 1 - Fungsi meghitung hash dari suatu berkas (SHA-256)
def hitung_hash(nama_berkas):
    sha256 = hashlib.sha256()
    
    with open(nama_berkas, "rb") as file:
        while True:
            data = file.read(4096)
            
            if not data:
                break
            
            sha256.update(data)
            
    return sha256.hexdigest()

# Soal 3 - Fungsi membaca data port dari file
def baca_ports_file():
    try:
        with open("ports.txt", "r") as file:
            data = file.readlines()
            
        ports = [baris.strip() for baris in data if baris.strip()]
        return ports
    
    except FileNotFoundError:
        print("File ports.txt tidak ditemukan, mulai dengan data kosong.")
        return []


# Program utama
while True:
    print("\nMenu Toolkit RKS:")
    print("1. Cek daftar port")
    print("2. Cek hash berkas (SHA-256)")
    print("3. Cek integritas berkas")
    print("0. Keluar")
    
    pilihan = input("Pilih menu (1/2/3/0): ").strip()
    
    if pilihan == "1":
        cek_ports()
        
    elif pilihan == "2":
        tampilan_hash()
        
    elif pilihan == "3":
        cek_integritas_berkas()
        
    elif pilihan == "0":
        print("Program selesai. Terima kasih!")
        
        break
    else:
        print("Pilihan tidak valid. Silakan pilih menu yang tersedia.")
        
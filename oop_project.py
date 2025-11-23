
from player import Hero_jungler, Hero_goldlaner, Hero_midlaner, Hero_explaner, Hero_roamer
import os

a = "="*100
while True:
    os.system("cls")
    print()
    print("Program by zyy".upper().center(100," "))
    print("Hero Level Power".upper().center(100," "))
    print(("--"*20).center(100," "))

    #Role Input
    role = input("\nPilih Hero (Jungler/Goldlaner/Midlaner/Explaner/Roamer) : ").lower() 
    print()

    #jungler
    if role == 'jungler':
        nama = input("Masukkan Nama Hero : ")
        power = int(input("Masukkan power Hero awal (1-99)  : "))
        print(a)
        print()

        if power < 1 or power > 99:
            print("Power harus diantara 1-99")
            lanjut = input("Tekan enter untuk melanjutkan...")
            continue
        elif power >= 1 and power <= 99:
            hero = Hero_jungler(nama,power,1)
            hero.info()
            while True:
                tambah_power = int(input("Masukkan Tambahan Power (0 untuk keluar) : "))
                if tambah_power == 0:
                    break
                hero.power = tambah_power
                print()
                hero.info()
                break
        tanya = input("Mau coba lagi? (y/n) : ").lower()
        if tanya == 'y':
            continue
        else:  
            break

    #goldlaner
    elif role == 'goldlaner':
        print()
        nama = input("Masukkan Nama Hero : ")
        power = int(input("Masukkan power Hero awal (1-99)  : "))
        print(a)
        print()

        if power < 1 or power > 99:
                print("Power harus diantara 1-99")
                lanjut = input("Tekan enter untuk melanjutkan...")
                continue
        elif power >= 1 and power <= 99:
            hero = Hero_goldlaner(nama,power,1)
            hero.info()
            while True:
                tambah_power = int(input("Masukkan Tambahan Power (0 untuk keluar) : "))
                if tambah_power == 0:
                    break
                hero.power = tambah_power
                print()
                hero.info()
                break
        tanya = input("Mau coba lagi? (y/n) : ").lower()
        if tanya == 'y':
            continue
        else:  
            break

    #midlaner
    elif role == 'midlaner':
        print()
        nama = input("Masukkan Nama Hero : ")
        power = int(input("Masukkan power Hero awal (1-99)  : "))
        print(a)
        print()

        if power < 1 or power > 99:
                print("Power harus diantara 1-99")
                lanjut = input("Tekan enter untuk melanjutkan...")
                continue
        elif power >= 1 and power <= 99:
            hero = Hero_midlaner(nama,power,1)
            hero.info()
            while True:
                tambah_power = int(input("Masukkan Tambahan Power (0 untuk keluar) : "))
                if tambah_power == 0:
                    break
                hero.power = tambah_power
                print()
                hero.info()
                break
        tanya = input("Mau coba lagi? (y/n) : ").lower()
        if tanya == 'y':
            continue
        else:  
            break

     #explaner
    elif role == 'explaner':
        print()
        nama = input("Masukkan Nama Hero : ")
        power = int(input("Masukkan power Hero awal (1-99)  : "))
        print(a)
        print()

        if power < 1 or power > 99:
                print("Power harus diantara 1-99")
                lanjut = input("Tekan enter untuk melanjutkan...")
                continue
        elif power >= 1 and power <= 99:
            hero = Hero_explaner(nama,power,1)
            hero.info()
            while True:
                tambah_power = int(input("Masukkan Tambahan Power (0 untuk keluar) : "))
                if tambah_power == 0:
                    break
                hero.power = tambah_power
                print()
                hero.info()
                break
        tanya = input("Mau coba lagi? (y/n) : ").lower()
        if tanya == 'y':
            continue
        else:  
            break

     #roamer
    elif role == 'roamer':
        print()
        nama = input("Masukkan Nama Hero : ")
        power = int(input("Masukkan power Hero awal (1-99)  : "))
        print(a)
        print()

        if power < 1 or power > 99:
                print("Power harus diantara 1-99")
                lanjut = input("Tekan enter untuk melanjutkan...")
                continue
        elif power >= 1 and power <= 99:
            hero = Hero_roamer(nama,power,1)
            hero.info()
            while True:
                tambah_power = int(input("Masukkan Tambahan Power (0 untuk keluar) : "))
                if tambah_power == 0:
                    break
                hero.power = tambah_power
                print()
                hero.info()
                break
        tanya = input("Mau coba lagi? (y/n) : ").lower()
        if tanya == 'y':
            continue
        else:  
            break

    else:
        print("Role tidak ditemukan, silakan coba lagi.")
        lanjut = input("Apakah Ingin Melanjutkan (y/n): ").lower()
        if lanjut == 'y':
            continue
        else:
            break
   
print()
print("Terima kasih telah menggunakan program ini.".upper().center(100," "))
print(a)

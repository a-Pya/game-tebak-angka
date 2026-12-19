import random

while True:
    my_number = random.randint(1, 15)
    kesempatan = 3
    berhasil = False

    print("==== CAN YOU GUESS MY NUMBER? ====\n")

    print("Aku menyimpan salah satu angka dari 1-15.")
    print("Kamu punya 3 kesempatan. Silakan tebak!\n")

    while kesempatan > 0:

        while True:
            try:
                tebakan = int(input("Masukkan tebakan: "))

                if tebakan < 1 or tebakan > 15:
                    print("Angkanya harus antara 1-15, ya.\n")
                    continue

                break

            except ValueError:
                print("Input yang dimasukkan harus berupa angka, ya.\n")

        if tebakan == my_number:
            print("\nGOOD JOB!")
            print("Pinter banget! Kamu berhasil menebak angka yang aku simpan!")
            berhasil = True
            break

        else:
            kesempatan -= 1

            if kesempatan == 0:
                print("\nSori, kesempatanmu dah habis!")

            else:
                if tebakan < my_number:
                    print("\nSori, tapi angkaku lebih besar dari ini.")
                else:
                    print("\nSori, tapi angkaku lebih kecil dari ini.")

                print(f"Ayo tebak lagi! Kesempatanmu masih {kesempatan}.\n")

    if not berhasil:
        print("\nGAME OVER!")
        print(f"Sebenarnya, angka yang aku simpan adalah {my_number}, hehe.\n")
        print("Tetap semangat, ya! Jangan menyerah, jangan berkecil hati.")
        print("Silakan coba lagi di lain waktu!\n")

    main_lagi = input("Mau bermain lagi? (y/n): ").strip().lower()

    if main_lagi != "y":
        break

    print("\nYuk, kita mulai permainan baru!\n")

print("\nTerima kasih telah bermain, datang lagi, ya!")
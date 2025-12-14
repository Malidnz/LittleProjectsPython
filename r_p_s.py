import random

secenekler = ('T', 'K', 'M')
oyuna_basla = input("Taş, kağıt, makas oynamak ister misiniz? \n-> Evet (e/E); Hayır (h/H) -> ").lower()

while oyuna_basla == 'e':
    print("\n--- Yeni Tur ---")
    pc_choices = random.choice(secenekler)
    while True:
        kullanici_secimi = input("Taş(T), Kağıt(K), Makas(M). Seç birini: ").upper()
        if kullanici_secimi in secenekler:
            break
        else:
            print("**Yanlış bir seçim yaptınız! Lütfen 'T', 'K' veya 'M' girin.**")
    print(f"\nSenin seçimin: **{kullanici_secimi}** | Bilgisayarın seçimi: **{pc_choices}**")

    if kullanici_secimi == pc_choices:
        print("Berabere! Tekrar deneyin.")
    elif (kullanici_secimi == 'T' and pc_choices == 'M') or \
            (kullanici_secimi == 'K' and pc_choices == 'T') or \
            (kullanici_secimi == 'M' and pc_choices == 'K'):
        print("**KAZANDIN! Tebrikler!**")
    else:
        print("**Kaybettin! Bir daha dene.**")
    oyuna_basla = input("\nTekrar oynamak ister misiniz? \n-> Evet (e/E); Hayır (h/H) -> ").lower()
print("\nOyunu sonlandırdınız. Güle güle!")


# PPM (P3) formatinda piksel sanati ureten program
# BLM101 Bilgisayar Muhendisligine Giris - Proje 2


def renk_al(mesaj):
    # Bu fonksiyon kullanicidan "R G B" seklinde 3 sayi alir ve 0-255 araligini kontrol eder.
    while True:
        try:
            parcalar = input(mesaj).split()
            if len(parcalar) != 3:
                print("Lutfen boslukla ayrilmis 3 sayi girin. Ornek: 255 0 0")
                continue
            r, g, b = map(int, parcalar)
            if 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255:
                return [r, g, b]
            print("Renk degerleri 0 ile 255 arasinda olmalidir!")
        except ValueError:
            print("Hatali giris! Sayisal degerler girin. Ornek: 255 0 0")


def sayi_al(mesaj, alt_sinir, ust_sinir):
    # Bu fonksiyon kullanicidan belirlenen alt ve ust sinirlar arasinda tam sayi alir.
    while True:
        try:
            deger = int(input(mesaj))
            if alt_sinir <= deger <= ust_sinir:
                return deger
            print(f"Lutfen {alt_sinir} ile {ust_sinir} arasinda bir sayi girin!")
        except ValueError:
            print("Hatali giris! Lutfen bir tam sayi girin.")


def satranc_deseni(genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon (x + y) toplaminin cift veya tek olmasina gore satranc tahtasi olusturur.
    resim = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            if (x + y) % 2 == 0:
                satir.append(renk1[:])
            else:
                satir.append(renk2[:])
        resim.append(satir)
    return resim


def cizgili_desen(genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon satir indeksinin (y) cift veya tek olmasina gore yatay cizgili desen olusturur.
    resim = []
    for y in range(yukseklik):
        secilen = renk1 if y % 2 == 0 else renk2
        satir = [secilen[:] for _ in range(genislik)]
        resim.append(satir)
    return resim


def gradyan_deseni(genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon soldan saga dogru renk1'den renk2'ye dogrusal renk gecisi hesaplar.
    resim = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            # Tek sutunlu gorsellerde sifira bolme hatasini onlemek icin kontrol yapilir.
            oran = x / (genislik - 1) if genislik > 1 else 0.0
            piksel = []
            for kanal in range(3):
                deger = renk1[kanal] + (renk2[kanal] - renk1[kanal]) * oran
                piksel.append(int(deger))
            satir.append(piksel)
        resim.append(satir)
    return resim


def ppm_yaz(dosya_adi, resim, genislik, yukseklik):
    # Bu fonksiyon piksel matrisini metin tabanli P3 PPM formatinda dosyaya yazar.
    with open(dosya_adi, "w", encoding="utf-8") as f:
        f.write("P3\n")
        f.write(f"{genislik} {yukseklik}\n")
        f.write("255\n")
        for satir in resim:
            piksel_metinleri = [f"{r} {g} {b}" for r, g, b in satir]
            f.write("  ".join(piksel_metinleri) + "\n")


def main():
    # Bu fonksiyon kullanici menusunu yonetir, secilen deseni uretir ve dosyaya kaydeder.
    print("=== PPM Piksel Sanati Uretici ===")
    print("1 - Satranc Tahtasi Deseni")
    print("2 - Renkli Cizgili Desen")
    print("3 - Iki Renk Arasi Gradyan (Gecis)")

    secim = sayi_al("Desen seciminiz (1-3): ", 1, 3)
    genislik = sayi_al("Gorsel genisligi (piksel, 1-500): ", 1, 500)
    yukseklik = sayi_al("Gorsel yuksekligi (piksel, 1-500): ", 1, 500)
    renk1 = renk_al("1. rengi girin (R G B): ")
    renk2 = renk_al("2. rengi girin (R G B): ")

    if secim == 1:
        resim = satranc_deseni(genislik, yukseklik, renk1, renk2)
    elif secim == 2:
        resim = cizgili_desen(genislik, yukseklik, renk1, renk2)
    else:
        resim = gradyan_deseni(genislik, yukseklik, renk1, renk2)

    dosya_adi = "resim.ppm"
    ppm_yaz(dosya_adi, resim, genislik, yukseklik)
    print(f"Basarili: '{dosya_adi}' ({genislik}x{yukseklik}) olusturuldu.")


if __name__ == "__main__":
    main()

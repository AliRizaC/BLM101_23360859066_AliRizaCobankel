# BLM101 - Dönem Projesi: Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)

## Öğrenci Bilgileri
- **Ad Soyad:** Ali Rıza Çobankel
- **Öğrenci Numarası:** 23360859066
- **Üniversite / Bölüm:** Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

## Proje Konusu
**2. Proje: Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)**

Bu projede, bilgisayarların görsel verileri ikilik sayı sisteminde ve RGB (Red, Green, Blue) renk modeliyle nasıl temsil ettiğini göstermek amacıyla Python kullanılarak metin tabanlı **PPM (Portable Pixmap - P3)** formatında görsel üreten bir konsol uygulaması geliştirilmiştir.

## Kurulum ve Çalıştırma

### Gereksinimler
- **Python 3.x** (Python 3.8 veya üzeri önerilir; standart kütüphane dışında ek bir paket gerektirmez.)

### Çalıştırma Adımları
1. Proje klasörüne geçin ve `src` dizinindeki Python dosyasını çalıştırın:
   ```bash
   python src/ppm_uretici.py
   ```
2. Terminal üzerinden istenen bilgileri sırayla girin:
   - Desen seçimi (`1`: Satranç Tahtası, `2`: Çizgili Desen, `3`: Gradyan)
   - Görsel genişliği ve yüksekliği (piksel cinsinden, `1-500` arası)
   - Kullanılacak iki rengin RGB değerleri (örneğin kırmızı için `255 0 0`, mavi için `0 0 255`)
3. İşlem tamamlandığında çalıştırılan dizinde `resim.ppm` dosyası oluşturulur. Bu dosya bir metin editörü ile açılarak piksel değerleri incelenebilir veya PPM destekleyen bir resim görüntüleyici (ör. GIMP, IrfanView, VS Code uzantıları) ile görsel olarak görüntülenebilir.

## Proje Yapısı
```text
├── README.md
├── sunum.pdf
└── src/
    ├── ppm_uretici.py
    └── resim.ppm
```

## Proje ve Algoritma Açıklaması

### PPM (P3) Dosya Formatı
PPM (Portable Pixmap), renkli raster (bitmap) görüntüleri saklamak için kullanılan en sade dosya formatlarından biridir. Programda metin tabanlı olan **P3** biçimi kullanılmıştır. Bir P3 dosyasının yapısı şu sırayla oluşur:
1. `P3` — Dosyanın metin tabanlı renkli PPM olduğunu belirten başlık etiketi.
2. `genislik yukseklik` — Görselin piksel cinsinden boyutları.
3. `255` — Her renk kanalının alabileceği en yüksek değer (8-bit, 0-255 aralığı).
4. Piksel verileri — Soldan sağa, yukarıdan aşağıya her piksel için `R G B` üçlüleri.

### Kod Mimarisi ve Fonksiyonlar
Program modüler bir yapıda [src/ppm_uretici.py](src/ppm_uretici.py) dosyasında toplanmıştır:

- **`renk_al(mesaj)`**: Kullanıcıdan boşlukla ayrılmış 3 tam sayı (`R G B`) alır. Girdinin 3 parçadan oluştuğunu, sayısal olduğunu ve her değerin `0` ile `255` arasında kaldığını doğrular.
- **`sayi_al(mesaj, alt_sinir, ust_sinir)`**: Menü seçimi ve boyut girişleri için belirli aralıktaki geçerli tam sayıları güvenli şekilde alır.
- **`satranc_deseni(genislik, yukseklik, renk1, renk2)`**: Her `(x, y)` koordinatı için `(x + y) % 2` işlemini uygular. Toplam çift ise `renk1`, tek ise `renk2` atanarak satranç tahtası deseni oluşturulur.
- **`cizgili_desen(genislik, yukseklik, renk1, renk2)`**: Satır indeksine (`y % 2`) bakarak çift satırları `renk1`, tek satırları `renk2` ile doldurur ve yatay çizgili desen üretir.
- **`gradyan_deseni(genislik, yukseklik, renk1, renk2)`**: Soldan sağa `oran = x / (genislik - 1)` oranını hesaplar. R, G ve B kanallarının her biri için `renk1[k] + (renk2[k] - renk1[k]) * oran` doğrusal geçiş formülünü uygulayarak iki renk arasında yumuşak geçiş oluşturur.
- **`ppm_yaz(dosya_adi, resim, genislik, yukseklik)`**: Üretilen 2 boyutlu piksel matrisini P3 başlık satırlarıyla birlikte `.ppm` dosyasına yazar.
- **`main()`**: Kullanıcı arayüzünü (menüyü) çalıştırır, girdileri alır, seçilen desene uygun fonksiyonu çağırır ve çıktıyı kaydeder.

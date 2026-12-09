# 1. Proje - Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)

## Öğrenci Bilgileri
* **Ad Soyad:** İrem Zeytin
* **Öğrenci Numarası:** 25360859040
* **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

## Proje Konusu
**1. Proje - Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü):** Python'ın hazır toplama (`+`) operatörü kullanılmadan, yalnızca temel mantık kapıları (`AND`, `OR`, `XOR`) fonksiyon olarak kodlanıp birbirine bağlanarak iki adet 4-bitlik ikilik sayıyı toplayan dijital devre simülatörüdür.

## Kurulum ve Çalıştırma
* **Gereksinimler:** Python 3.x (Herhangi bir harici kütüphane gerektirmez, standart Python kurulumu yeterlidir).
* **Çalıştırma Adımları:**
  1. Depoyu bilgisayarınıza indirin veya klonlayın.
  2. Terminal veya komut istemcisinde proje ana dizinine gelip aşağıdaki komutu çalıştırın:
     ```bash
     python src/full_adder.py
     ```
  3. Ekrana gelen yönergeye göre 4 haneli iki adet ikilik (`0` ve `1` tabanlı) sayı girin.

## Proje ve Algoritma Açıklaması
Proje, donanımdaki **4-Bit Ripple-Carry Adder** mimarisini modüler fonksiyonlarla yazılıma aktarır:
* **`AND(a, b)`, `OR(a, b)`, `XOR(a, b)`:** Bit düzeyindeki operatörler (`&`, `|`, `^`) kullanılarak temel mantık kapılarının doğruluk tablolarını simüle eder.
* **`half_adder(a, b)`:** İki giriş bitini `XOR` kapısı ile toplayarak `toplam` bitini, `AND` kapısı ile işleyerek `elde` (carry) bitini üretir.
* **`full_adder(a, b, cin)`:** İki adet `half_adder` ve bir adet `OR` kapısını birleştirir; önceki basamaktan gelen eldeyi (`cin`) de hesaba katarak basamak toplamını ve yeni çıkış eldesini (`cout`) döndürür.
* **`ikilik_al(mesaj)`:** Kullanıcıdan alınan girdinin tam 4 karakter uzunluğunda ve yalnızca `0` ile `1` rakamlarından oluştuğunu doğrular.
* **`dort_bit_topla(x, y)`:** En anlamsız bitten (LSB - sağdaki bit) en anlamlı bite (MSB - soldaki bit) doğru döngüyle ilerleyerek her basamağı `full_adder` fonksiyonuna gönderir, çıkan eldeyi bir sonraki sol basamağa aktarır ve taşma (`Overflow`) durumunu hesaplar.

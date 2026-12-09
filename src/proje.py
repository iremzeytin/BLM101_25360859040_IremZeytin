# Sanal Mantık Kapıları ile 4-Bit Tam Toplayıcı (Ripple-Carry Adder)


# 1) Temel mantık kapılarını bitsel operatörlerle tanımlıyoruz.

def AND(a, b):
    return a & b

def OR(a, b):
    return a | b

def XOR(a, b):
    return a ^ b


# 2) Yarım Toplayıcı (Half Adder): İki biti toplar; toplamı ve eldeyi döndürür.

def half_adder(a, b):
    toplam = XOR(a, b)
    elde = AND(a, b)
    return toplam, elde


# 3) Tam Toplayıcı (Full Adder): İki yarım toplayıcı ve bir OR kapısı kullanarak
# iki bit ile birlikte bir önceki basamaktan gelen eldeyi (cin) toplar

def full_adder(a, b, cin):
    ara_toplam, elde1 = half_adder(a, b)
    toplam, elde2 = half_adder(ara_toplam, cin)
    cout = OR(elde1, elde2)  # İki eldeden biri bile 1 ise çıkış eldesi 1 olur
    return toplam, cout


# 4) Kullanıcıdan sadece 0 ve 1'lerden oluşan 4 haneli ikilik sayı alır.

def ikilik_sayi_al(mesaj):
    while True:
        girilen = input(mesaj).strip()

        if len(girilen) != 4:
            print("Hata: Lütfen tam 4 haneli bir sayı girin (örnek: 1011)!")
            continue

        # Girilen tüm karakterlerin 0 veya 1 olduğunu kontrol ediyoruz
        gecerli = True
        for karakter in girilen:
            if karakter != "0" and karakter != "1":
                gecerli = False
                break

        if gecerli:
            return girilen
        else:
            print("Hata: Sayı yalnızca 0 ve 1 rakamlarından oluşmalıdır.")


# 5) 4-bitlik iki sayıyı sağdan sola doğru (basamak basamak) toplar
def dort_bit_topla(sayi1, sayi2):
    # Metin olarak alınan sayıları işlem yapabilmek için int listesine çeviriyoruz
    x_bitleri = []
    y_bitleri = []
    for i in range(4):
        x_bitleri.append(int(sayi1[i]))
        y_bitleri.append(int(sayi2[i]))

    elde = 0  # En sağdaki ilk basamak için başlangıç eldesi 0 kabul edilir
    sonuc = [0, 0, 0, 0]

    print("\n--- Adım Adım Toplama (Sağdan Sola) ---")
    # İndeks 3 en sağdaki (en anlamsız), indeks 0 ise en soldaki (en anlamlı) bittir
    for i in range(3, -1, -1):
        a = x_bitleri[i]
        b = y_bitleri[i]

        toplam, yeni_elde = full_adder(a, b, elde)
        sonuc[i] = toplam

        print(f"{3 - i}. bit: a={a}, b={b}, gelen elde={elde} -> toplam={toplam}, çıkan elde={yeni_elde}")
        elde = yeni_elde  # Çıkan elde bir sonraki basamağa taşınır

    return sonuc, elde


# 6) Programın çalıştığı ana kısım
print("=== 4-Bit Tam Toplayıcı Simülatörü ===")
x = ikilik_sayi_al("Birinci 4-bit sayıyı girin (örn: 1011): ")
y = ikilik_sayi_al("İkinci 4-bit sayıyı girin  (örn: 0110): ")

sonuc_listesi, tasma = dort_bit_topla(x, y)

# Liste halindeki bitleri '+' kullanmadan yan yana metin olarak birleştiriyoruz
sonuc_str = ""
for bit in sonuc_listesi:
    sonuc_str = f"{sonuc_str}{bit}"

print("\n--- Sonuç ---")
print(f"  {x}")
print(f"  {y}")
print("  ----")
print(f"  {sonuc_str}  (4-bit sonuç)")
print(f"Son elde / Taşma biti (Carry Out): {tasma}")

if tasma == 1:
    print(f"Son elde 1 olduğu için taşma oluştu! 5-bit tam sonuç: {tasma}{sonuc_str}")
else:
    print("Taşma oluşmadı, sonuç 4 bite sığdı.")
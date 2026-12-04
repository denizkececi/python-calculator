def topla(x, y):
    return x + y

def çıkar(x, y):
    return x - y

def çarp(x, y):
    return x * y

def böl(x, y):
    if y == 0:
        return "Hata: Bir sayı sıfıra bölünemez!"
    return x / y

print("--- Hesap Makinesi ---")
print("1. Toplama (+)")
print("2. Çıkarma (-)")
print("3. Çarpma (*)")
print("4. Bölme (/)")

while True:
    secim = input("\nİşlem seçin (1/2/3/4) veya çıkış için 'q': ")

    if secim == 'q':
        print("Çıkış yapılıyor...")
        break

    if secim in ('1', '2', '3', '4'):
        try:
            sayi1 = float(input("İlk sayıyı girin: "))
            sayi2 = float(input("İkinci sayıyı girin: "))
        except ValueError:
            print("Lütfen geçerli bir sayı girin!")
            continue

        if secim == '1':
            print(f"Sonuç: {topla(sayi1, sayi2)}")
        elif secim == '2':
            print(f"Sonuç: {çıkar(sayi1, sayi2)}")
        elif secim == '3':
            print(f"Sonuç: {çarp(sayi1, sayi2)}")
        elif secim == '4':
            print(f"Sonuç: {böl(sayi1, sayi2)}")
    else:
        print("Geçersiz seçim, tekrar deneyin.")


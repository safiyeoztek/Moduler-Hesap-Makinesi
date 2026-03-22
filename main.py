from operations import *
from utils import *

try:
    print("1 - Toplama\n2 - Çıkarma\n3 - Çarpma\n4 - Bölme\n5 - Çıkış\n")
    while True:
        secim = input("Seçiminiz: ")

        if secim == '5':
            print("Programdan çıkılıyor...")

        sayi1 = sayi_al("1. sayı: ")
        sayi2 = sayi_al("2. sayı: ")

        if secim == '1':
              print(f"Sonuç: {topla(sayi1, sayi2)}")
        elif secim == '2':
              print(f"Sonuç: {cikar(sayi1, sayi2)}")
        elif secim == '3':
              print(f"Sonuç: {carp(sayi1, sayi2)}")
        elif secim == '4':
              print(f"Sonuç: {bol(sayi1, sayi2)}")
except ZeroDivisionError:
     print("HATA: Bir sayı sıfıra bölünemez!")
except Exception as e:
     print(f"Beklenmedik bir hata oluştu: {e}")
finally:
     print("-" * 20)

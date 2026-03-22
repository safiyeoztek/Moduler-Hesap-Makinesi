def sayi_al(sayi):
    while True:
        try:
            deger = float(input(sayi))
            return deger
        except ValueError:
            print("HATA: Lütfen geçerli bir sayı giriniz!") 
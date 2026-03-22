# Modüler Hesap Makinesi (Modular Calculator with Error Handling)
### Bu proje, matematiksel işlemleri farklı modüllere ayırarak yöneten ve çalışma anında oluşabilecek hataları (sıfıra bölme, yanlış girdi vb.) profesyonelce yakalayan gelişmiş bir hesap makinesi uygulamasıdır.

## Ne Yapıyor?
* Modüler Yapı: Matematiksel işlemleri (operations) ve yardımcı fonksiyonları (utils) ana koddan ayırarak temiz bir mimari sunar.

* Hata Yakalama: ZeroDivisionError gibi spesifik hataları ve beklenmedik diğer sistem hatalarını try-except blokları ile yönetir.

* Güvenli Girdi: sayi_al gibi yardımcı fonksiyonlar aracılığıyla kullanıcıdan alınan verileri kontrol eder.

* Süreç Takibi: finally bloğu sayesinde hata oluşsa bile işlem sonunda görsel bir ayrıştırıcı (---) basarak akışı temiz tutar.

## Hangi Konular Var?
* Modüler Programlama: import * kullanımı ile harici dosyalardan fonksiyon çağırma.

* Hata Yönetimi (Exception Handling): try, except, finally bloklarının stratejik kullanımı.

* Hiyerarşik Kontrol: Spesifik hatalardan (ZeroDivisionError) genel hatalara (Exception) doğru sıralı kontrol.

* Kod Organizasyonu: Mantıksal işlemlerin ve arayüz (terminal) akışının birbirinden ayrılması.

## Nasıl Çalıştırılır?
* Bilgisayarınızda Python yüklü olduğundan emin olun.

* operations.py ve utils.py dosyalarının ana dosya ile aynı dizinde olduğundan emin olun.

* Terminalden uygulamayı başlatın:

```Bash
python main.py

```
* İşlem numarasını seçip sayıları girerek güvenli hesaplama deneyimini test edin.

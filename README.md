# Hiç kapanmayan dünya

Küçük yapay canlılarla dolu bir dünya. Canlılar yemek arıyor, yavru yapıyor, hastalanıyor ve ölüyor. Özellikleri yavrularına geçiyor. Kimlerin hayatta kalacağına ben karar vermiyorum, nesiller geçtikçe izleyip ölçüyorum.

## Soru

Bu dünyada bir hastalık var. Bir de **şifacılar** var: hiç hasta olmuyorlar ve hastaları iyileştirebiliyorlar. Ama her iyileştirme kendi enerjilerinden gidiyor.

**Başkasına yardım etmek sana zarar veriyorsa, iyilik nesiller boyunca ayakta kalabilir mi?**

## Ne buldum?

Her kural için 10 dünya çalıştırdım, her biri 25.000 adım sürdü.

| Kural | Şifacıların yok olduğu dünya |
|---|---|
| Şifacılar her hastaya yardım edebiliyor | 10'da 8 |
| Yalnızca zayıf düşmüş hastalara yardım ediyorlar | 10'da 1 |

Herkese yardım eden şifacılar enerjilerini tüketiyor, az yavru bırakıyor ve çoğu dünyada yok oluyor. Yardımı yalnızca gerçekten ihtiyacı olana verdiklerinde ise neredeyse her dünyada hayatta kalıyorlar.

## Beni en çok ne şaşırttı?

Sonucu değiştiren şeyin tek satırlık bir kural olması. Yardımın bedeli aynı, canlılar aynı, dünya aynı. Yalnızca "kime yardım ediyorsun?" sorusunun cevabı değişti ve 8, 1'e indi. Çalıştırmadan önce yine 7-8 çıkacağını tahmin etmiştim.

## Çalıştırmak için

Python 3 yeterli, başka bir şey kurmak gerekmiyor.

```
python dunya.py
```

| Tuş | Ne yapar? |
|---|---|
| S | 20 canlıyı şifacı yapar (sarı) |
| H | Hastalığı başlatır (mor) |
| Boşluk | Durdurur, devam ettirir |
| Yukarı / aşağı ok | Hızlandırır, yavaşlatır |
| R | Yeni dünya |

Ölçümleri tekrarlamak için `python deney.py`. Pencere açmadan 10 dünya çalıştırır, biraz sürer. Herkese yardım edilen hali görmek için `dunya.py` içinde `ZAYIF_SINIRI` değerini çok büyük bir sayı yapın, örneğin 1000.

## Sınırları

Bu gerçek hayatın değil, kurallarını benim koyduğum küçük bir dünyanın sonucu. 10'ar dünya farkı görmeye yetiyor, kesin oran vermeye yetmiyor.

## Nasıl yapıldı?

Python'la, kodlamaya uzun bir aradan sonra dönerken yazdım. Pencere ve dünyanın iskeleti Claude ile hazırlandı. Hastalık, şifacılar, yardım kuralları ve deneyler adım adım, Claude'un rehberliğinde benim yazdığım kısım.

from dunya import Canli, rastgele_yer, bir_adim, ortalama_hiz, hastalik_baslat, sifaci_baslat


def ort_yardim(dunya):
    sifacilar = [canli for canli in dunya if canli.sifaci]
    if len(sifacilar) == 0: return None
    
    toplam = 0
    for sifaci in sifacilar:
        toplam += sifaci.yardim
    return toplam / len(sifacilar)

def bir_dunya():
    dunya = [Canli(*rastgele_yer(), hiz=1) for _ in range(30)]
    yiyecekler = [rastgele_yer() for _ in range(100)]

    for adim in range(25000):
        if adim == 3000:
            sifaci_baslat(dunya)
            hastalik_baslat(dunya)
        if adim > 3000 and adim % 1000 == 0:
            hastalik_baslat(dunya)
        dunya, yiyecekler=bir_adim(dunya,yiyecekler)
        
    sifaci_sayisi = len([canli for canli in dunya if canli.sifaci])
    ortalama_yardim_degeri = ort_yardim(dunya)
    
    return sifaci_sayisi,ortalama_yardim_degeri


sifaci_sayisi_toplam = 0

for _ in range(10):
    sifaci_sayisi, sifaci_yardim_degeri=bir_dunya()
    
    sifaci_sayisi_toplam += sifaci_sayisi
    
    yazi = f"{sifaci_yardim_degeri:.2f}" if sifaci_yardim_degeri is not None else "yok"
    print(f"Şifacı Sayısı:{sifaci_sayisi} Yardım Değeri:{yazi}\n")
    
sifaci_sayisi_ortalama = sifaci_sayisi_toplam/10

print(f"Ortalama Şifacı Sayısı:{sifaci_sayisi_ortalama}\n")
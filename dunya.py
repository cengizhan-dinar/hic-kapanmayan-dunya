"""
Hiç kapanmayan dünya, sürüm 1

Çalıştırmak için VS Code'da sağ üstteki üçgene bas
ya da terminale şunu yaz:  python dunya.py

Sende üç görev var. Dosyada GÖREV kelimesini ara.
Pencerenin üstünde hangi görevlerin tamam olduğu yazar.
"""

import math
import random
import tkinter as tk

# ---------------------------------------------------------------
# Dünyanın yasaları: bu sayıları istediğin gibi değiştirebilirsin
# ---------------------------------------------------------------
GENISLIK = 360
YUKSEKLIK = 230
YASAMANIN_BEDELI = 0.05     # her canlı her adımda bu kadar enerji harcar
HIZIN_FIYATI = 0.004        # hızın karesiyle çarpılır
YIYECEK_ENERJISI = 20
YIYECEK_IHTIMALI = 0.6      # her adımda yeni yiyecek düşme ihtimali
COGALMA_ESIGI = 80
FARK = 0.30                 # yavrunun hızı en çok %30 farklı olabilir
YAS_SINIRI = 3000
IYILESTIRME_BEDELI = 5      # Bir hastayı iyileştiren şifacı bu kadar enerji kaybedecek.
IYILESTIRME_VAR = True
ZAYIF_SINIRI = 20


# ---------------------------------------------------------------
# Senin yazacağın kısım
# ---------------------------------------------------------------
def yaslan(canli):
    canli.yas += 1
    if canli.yas > YAS_SINIRI:
        canli.yasiyor=False

def ortalama_hiz(dunya):
    if len(dunya) == 0:
        return 0
    toplam_hiz = 0
    for canli in dunya:
        toplam_hiz += canli.hiz
    return toplam_hiz / len(dunya)


def en_hizli(dunya): 
    if len(dunya) == 0:
        return None
    en_hizli_canli = dunya[0]
    for canli in dunya:
        if canli.hiz > en_hizli_canli.hiz:
            en_hizli_canli = canli
    return en_hizli_canli

def hastalik_baslat(dunya):
    sifaci_degil = [canli for canli in dunya if canli.sifaci==False]
    if len(sifaci_degil) <= 0:
        return
    for i in range(5):
        random.choice(sifaci_degil).hasta = 500

def hastalik_adimi(dunya):
    hastalar = [canli for canli in dunya if canli.hasta > 0]
    for canli in dunya:
        if canli.hasta > 0:           
            canli.enerji -= 0.06
            canli.hasta -= 1
        elif not canli.sifaci:
            for diger in hastalar:     
                if (canli.x - diger.x) ** 2 + (canli.y - diger.y) ** 2 < 64:
                    if random.random() < 0.1:
                        canli.hasta=500
                        
def sifaci_baslat(dunya):
    for i in range(20):
        canli = random.choice(dunya)
        canli.yardim = random.random()
        canli.sifaci=True
        canli.hasta = 0                  
                        

def iyilestir(dunya):
    sifacilar = [canli for canli in dunya if canli.sifaci]
    for sifaci in sifacilar:
        for canli in dunya:     
            if (sifaci.x - canli.x) ** 2 + (sifaci.y - canli.y) ** 2 < 64:
                if canli.hasta > 0 and random.random() < sifaci.yardim and canli.enerji < ZAYIF_SINIRI:
                    canli.hasta = 0
                    sifaci.enerji -= IYILESTIRME_BEDELI


def en_yakin_yemek(canli, yiyecekler):
    if len(yiyecekler) == 0:
        return None
    en_yakin_yemek = None
    en_yakin_yemek_uzakligi = float("inf")
    for (x,y) in yiyecekler:
        mevcut_uzaklik = ( x - canli.x) ** 2  + (y - canli.y) ** 2
        if  mevcut_uzaklik < en_yakin_yemek_uzakligi:
            en_yakin_yemek_uzakligi = mevcut_uzaklik
            en_yakin_yemek = x,y
    return en_yakin_yemek

def aci_farki(canli, x, y):
    # Yemeğe dönmek için ne kadar dönmeli? 0: tam önünde, artı ya da eksi: iki yandan biri
    fark = math.atan2(y - canli.y, x - canli.x) - canli.yon
    return math.atan2(math.sin(fark), math.cos(fark))

def sikistir(sayi):
    sayi = max(-50, min(50, sayi))
    return 1 / (1 + math.exp(-sayi))

def dusun(canli, yiyecekler):
    yemek = en_yakin_yemek(canli,yiyecekler)
    if yemek == None : return
    x,y = yemek
    aci = aci_farki(canli,x,y)
    canli.yon += canli.beyin * aci
    uzaklik = math.hypot(x - canli.x, y - canli.y) / 100
    canli.gaz = sikistir((canli.agirlik * uzaklik) + canli.taban)
    
def ortalama_beyin(dunya):
    if len(dunya) == 0 : return 0
    toplam_beyin = 0
    for canli in dunya:
        toplam_beyin += canli.beyin
    return toplam_beyin / len(dunya)
    
    
    
    
# ---------------------------------------------------------------
# Canlı
# ---------------------------------------------------------------
class Canli:
    def __init__(self, x, y, hiz, enerji=40):
        self.x = x
        self.y = y
        self.hiz = hiz
        self.enerji = enerji
        self.yon = random.uniform(0, 2 * math.pi)
        self.yas = 0
        self.yasiyor = True
        self.hasta = 0
        self.sifaci = False
        self.yardim = 0
        self.beyin = 0
        self.gaz = 1
        self.agirlik = 0
        self.taban = 0

    def ilerle(self):
        self.yon += random.uniform(-0.25, 0.25)
        self.x = (self.x + math.cos(self.yon) * (self.hiz * self.gaz)) % GENISLIK
        self.y = (self.y + math.sin(self.yon) * (self.hiz * self.gaz)) % YUKSEKLIK

    def ye(self, yiyecekler):
        kalan = []
        for (x, y) in yiyecekler:
            if (x - self.x) ** 2 + (y - self.y) ** 2 < 49:    # 7 birimden yakınsa
                self.enerji += YIYECEK_ENERJISI
            else:
                kalan.append((x, y))
        return kalan

    def cogal(self):
        self.enerji /= 2
        yavru_hizi = self.hiz * random.uniform(1 - FARK, 1 + FARK)
        yavru = Canli(self.x, self.y, yavru_hizi, self.enerji)
        yavru.sifaci = self.sifaci
        yavru.yardim = min(1, max(0, self.yardim + random.uniform(-0.1, 0.1)))
        yavru.beyin = self.beyin + random.uniform(-0.1, 0.1)
        yavru.agirlik = self.agirlik + random.uniform(-0.3, 0.3)
        yavru.taban = self.taban + random.uniform(-0.3,0.3)
        return yavru


# ---------------------------------------------------------------
# Dünyanın bir adımı
# ---------------------------------------------------------------
def rastgele_yer():
    return random.uniform(0, GENISLIK), random.uniform(0, YUKSEKLIK)


def bir_adim(dunya, yiyecekler):
    if random.random() < YIYECEK_IHTIMALI:
        yiyecekler.append(rastgele_yer())

    yavrular = []
    hastalik_adimi(dunya)
    if IYILESTIRME_VAR : iyilestir(dunya)
    for canli in dunya:
        dusun(canli,yiyecekler)
        canli.ilerle()
        canli.enerji -= YASAMANIN_BEDELI
        canli.enerji -= HIZIN_FIYATI * (canli.hiz * canli.gaz) ** 2
        yiyecekler = canli.ye(yiyecekler)
        yaslan(canli)
        if canli.enerji > COGALMA_ESIGI:
            yavrular.append(canli.cogal())
        if canli.enerji <= 0:
            canli.yasiyor = False

    dunya = [canli for canli in dunya if canli.yasiyor] + yavrular
    return dunya, yiyecekler


# ---------------------------------------------------------------
# Görevleri sınayan kod: önce küçük, cevabını bildiğimiz örneklerle dene
# ---------------------------------------------------------------
def gorevleri_sina():
    genc, yasli = Canli(0, 0, 1), Canli(0, 0, 1)
    yasli.yas = YAS_SINIRI
    yaslan(genc)
    yaslan(yasli)
    gorev1 = genc.yas == 1 and genc.yasiyor and not yasli.yasiyor

    a, b, c = Canli(0, 0, 1), Canli(0, 0, 6), Canli(0, 0, 2)
    gorev2 = ortalama_hiz([a, b, c]) == 3 and ortalama_hiz([]) == 0
    gorev3 = en_hizli([a, b, c]) is b and en_hizli([a]) is a and en_hizli([]) is None
    # Görev 3 boşken de [] için None döner, o yüzden üç örnek birlikte sınanıyor.
    return [gorev1, gorev2, gorev3]


# ---------------------------------------------------------------
# Pencere: burayı şimdilik okuman gerekmiyor
# ---------------------------------------------------------------
OLCEK = 2
GRAFIK = 120


class Pencere:
    def __init__(self):
        self.kok = tk.Tk()
        self.kok.title("Hiç kapanmayan dünya")
        self.kok.configure(bg="#ffffff")
        en, boy = GENISLIK * OLCEK, YUKSEKLIK * OLCEK
        self.durum = tk.Label(self.kok, font=("Segoe UI", 12), bg="#ffffff", fg="#444444", anchor="w")
        self.durum.pack(fill="x", padx=12, pady=(10, 4))
        self.tuval = tk.Canvas(self.kok, width=en, height=boy, bg="#ffffff", highlightthickness=1, highlightbackground="#cccccc")
        self.tuval.pack(padx=12)
        self.bilgi = tk.Label(self.kok, font=("Segoe UI", 13), bg="#ffffff", fg="#111111", anchor="w")
        self.bilgi.pack(fill="x", padx=12, pady=(8, 2))
        self.grafik = tk.Canvas(self.kok, width=en, height=GRAFIK, bg="#ffffff", highlightthickness=0)
        self.grafik.pack(padx=12)
        tk.Label(self.kok, text="Boşluk: durdur    Yukarı / aşağı ok: hızlandır / yavaşlat    R: yeni dünya",
                 font=("Segoe UI", 10), bg="#ffffff", fg="#777777", anchor="w").pack(fill="x", padx=12, pady=(4, 10))
        self.kok.bind("<space>", lambda olay: self.durdur())
        self.kok.bind("<Up>", lambda olay: self.hizlandir(2))
        self.kok.bind("<Down>", lambda olay: self.hizlandir(0.5))
        self.kok.bind("<Key-r>", lambda olay: self.yeni())
        self.kok.bind("<Key-h>", lambda olay: hastalik_baslat(self.dunya))
        self.kok.bind("<Key-s>", lambda olay: sifaci_baslat(self.dunya))

        self.gorevler = gorevleri_sina()
        yazi = "    ".join(f"Görev {i}: {'tamam' if oldu else 'bekliyor'}" for i, oldu in enumerate(self.gorevler, 1))
        self.durum.config(text=yazi)
        print(yazi)
        self.kare_basina = 4
        self.calisiyor = True
        self.yeni()

    def yeni(self):
        self.dunya = [Canli(*rastgele_yer(), hiz=1) for _ in range(30)]
        self.yiyecekler = [rastgele_yer() for _ in range(100)]
        self.adim = 0
        self.gecmis = []

    def durdur(self):
        self.calisiyor = not self.calisiyor

    def hizlandir(self, kat):
        self.kare_basina = int(min(32, max(1, self.kare_basina * kat)))

    def don(self):
        if self.calisiyor and self.dunya:
            for _ in range(self.kare_basina):
                self.dunya, self.yiyecekler = bir_adim(self.dunya, self.yiyecekler)
                self.adim += 1
                if self.adim % 50 == 0:
                    self.gecmis.append((len(self.dunya), ortalama_hiz(self.dunya)))
        self.ciz()
        self.kok.after(20, self.don)

    def ciz(self):
        t = self.tuval
        t.delete("all")
        for (x, y) in self.yiyecekler:
            x, y = x * OLCEK, y * OLCEK
            t.create_oval(x - 3, y - 3, x + 3, y + 3, fill="#639922", outline="")
        for canli in self.dunya:
            x, y = canli.x * OLCEK, canli.y * OLCEK
            t.create_oval(x - 6, y - 6, x + 6, y + 6, fill="#F2C230" if canli.sifaci else "#7F4FC9" if canli.hasta > 0 else "#378ADD", outline="")
        if self.gorevler[2] and self.dunya:
            sampiyon = en_hizli(self.dunya)
            x, y = sampiyon.x * OLCEK, sampiyon.y * OLCEK
            t.create_oval(x - 12, y - 12, x + 12, y + 12, outline="#D85A30", width=3)
            t.create_text(x, y - 22, text=f"en hızlı: {sampiyon.hiz:.2f}", fill="#D85A30", font=("Segoe UI", 11))

        hiz = ortalama_hiz(self.dunya)
        hiz_yazisi = f"{hiz:.2f}" if hiz is not None else "Görev 2 bitince görünecek"
        sari = len([c for c in self.dunya if c.sifaci])
        mor = len([c for c in self.dunya if c.hasta > 0])
        self.bilgi.config(text=f"Adım {self.adim}   Canlı {len(self.dunya)}   Şifacı {sari}   Hasta {mor}   Ortalama hız: {hiz_yazisi}   Ortalama beyin: {ortalama_beyin(self.dunya):.2f}")
        self.grafik_ciz()

    def grafik_ciz(self):
        g, en = self.grafik, GENISLIK * OLCEK
        g.delete("all")
        if len(self.gecmis) < 2:
            return
        seyrek = self.gecmis[::max(1, len(self.gecmis) // 300)]
        sira = [("canlı sayısı", "#378ADD", [n for n, h in seyrek], 300, 0)]
        if seyrek[-1][1] is not None:
            hizlar = [h or 0 for n, h in seyrek]
            sira.append(("ortalama hız", "#D85A30", hizlar, max(3, max(hizlar) * 1.1), 1))
        for ad, renk, degerler, ust, i in sira:
            noktalar = []
            for k, deger in enumerate(degerler):
                noktalar += [k / (len(degerler) - 1) * en, GRAFIK - 6 - min(deger, ust) / ust * (GRAFIK - 30)]
            g.create_line(noktalar, fill=renk, width=2)
            g.create_text(8 + 110 * i, 8, text=ad, fill=renk, anchor="nw", font=("Segoe UI", 10))


if __name__ == "__main__":
    pencere = Pencere()
    pencere.don()
    pencere.kok.mainloop()

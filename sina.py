from dunya import Canli, en_yakin_yemek

canli = Canli(0, 0, 1)
print(en_yakin_yemek(canli, [(10, 0), (3, 0), (50, 50)]))   # (3, 0) olmalı
print(en_yakin_yemek(canli, []))                            # None olmalı

canli2 = Canli(50, 50, 1)
print(en_yakin_yemek(canli2, [(10, 0), (3, 0), (52, 50)]))   # (52, 50) olmalı
print(en_yakin_yemek(canli2, [(3, 0), (60, 50)]))   # (60, 50) olmalı
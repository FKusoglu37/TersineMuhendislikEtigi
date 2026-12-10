#!/usr/bin/env python3
"""Karar motorunun tüm girdi kombinasyonlarında ürettiği kararların dağılımı.

Her lisans, amaç ve dört bayrak (yazılı izin, sözleşme yasağı, kod kopyalanacak,
bildirim programı) kombinasyonu için karar üretilir ve hangi kuralın kararı
belirlediği sayılır. Sonuçlar docs/degerlendirme.md dosyasında yorumlanır.

Kural adları, gerekçe metninin ilk cümlesinden eşleştirilir. Gerekçe metinleri
değiştirilirse bu eşleştirme de güncellenmelidir.
"""

import itertools
from collections import Counter

from karar_motoru import AMACLAR, LISANSLAR, Eylem, degerlendir

KURAL_ETIKETLERI = [
    ("Sonuçta kod kopyalanacak", "1 kopyalama"),
    ("Sahibinden yazılı izin", "2 yazılı izin"),
    ("Amaç rekabet üstünlüğü", "3 rekabet ya da oyun amacı"),
    ("Satıcının açık bildirim", "4 bildirim programı"),
    ("Lisans (", "5 açık lisans"),
    ("Kullanım sözleşmesi tersine", "6 sözleşme yasağı"),
    ("Dar amaçlı bir istisna", "7 birlikte çalışabilirlik ya da güvenlik istisnası"),
    ("Kapalı lisanslı yazılım", "8 kapalı lisans, anlama amacı"),
    ("Lisans bilinmiyor", "9 bilinmeyen lisans, anlama amacı"),
    ("Durum belirsiz", "10 varsayılan (ulaşılmaz)"),
]


def kural_adi(gerekce: str) -> str:
    return next((etiket for on_ek, etiket in KURAL_ETIKETLERI if gerekce.startswith(on_ek)),
                "bilinmeyen kural")


def analiz():
    karar_sayilari = Counter()
    kural_sayilari = Counter()
    toplam = 0
    for lisans, amac, yazili_izin, sozlesme_yasaklar, kod_kopyalanacak, bildirim in itertools.product(
        sorted(LISANSLAR), sorted(AMACLAR), [False, True], [False, True], [False, True], [False, True]
    ):
        karar, gerekce = degerlendir(Eylem(
            lisans=lisans,
            amac=amac,
            yazili_izin=yazili_izin,
            sozlesme_yasaklar=sozlesme_yasaklar,
            kod_kopyalanacak=kod_kopyalanacak,
            satici_bildirim_programi=bildirim,
        ))
        toplam += 1
        karar_sayilari[karar.value] += 1
        kural_sayilari[kural_adi(gerekce)] += 1
    return toplam, karar_sayilari, kural_sayilari


def main():
    toplam, karar_sayilari, kural_sayilari = analiz()
    print(f"Toplam girdi kombinasyonu: {toplam}")
    print("\nKarar dağılımı:")
    for karar, sayi in karar_sayilari.most_common():
        print(f"  {karar}: {sayi} (%{100 * sayi / toplam:.1f})")
    print("\nKararı belirleyen kural:")
    for _, etiket in KURAL_ETIKETLERI:
        print(f"  {etiket}: {kural_sayilari.get(etiket, 0)}")
    if kural_sayilari.get("bilinmeyen kural"):
        print(f"  bilinmeyen kural: {kural_sayilari['bilinmeyen kural']}")


if __name__ == "__main__":
    main()

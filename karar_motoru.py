"""Tersine mühendislik için etik karar desteği.

Bu modül, etik karar matrisinin kurallarını uygular: bir eylemin lisans,
izin, amaç ve kopyalama durumuna göre serbest, koşullu ya da yapma kararını
ve gerekçesini üretir. Bir hukuki görüş değildir.

Kuralların sırası ve kapsamı için README.md ve docs/degerlendirme.md dosyalarına bakın.
"""

from dataclasses import dataclass
from enum import Enum


class Karar(Enum):
    SERBEST = "serbest"
    KOSULLU = "koşullu"
    YAPMA = "yapma"


# Lisans kategorileri. Serbest metin girişi kabul edilmez.
LISANSLAR = {"mit", "apache-2.0", "gpl-3.0", "tescilli", "bilinmiyor"}

# Amaç kategorileri. Serbest metin girişi kabul edilmez.
AMACLAR = {
    "anlama",                   # kodu veya davranışı anlamak, hata ayıklamak
    "birlikte_calisabilirlik",  # uyumluluk için arayüz bilgisi çıkarmak
    "guvenlik_arastirmasi",     # açık bulup sorumlu biçimde bildirmek
    "rekabet_klonlama",         # rakip ürünü kopyalamak ya da taklit etmek
    "oyun_avantaji",            # oyunda haksız avantaj sağlamak
}

# Açık kaynak lisansları: analiz ve değişikliği genel olarak engellemez.
ACIK_LISANSLAR = {"mit", "apache-2.0", "gpl-3.0"}


@dataclass(frozen=True)
class Eylem:
    """Değerlendirilen tek bir tersine mühendislik eylemi."""

    lisans: str                             # LISANSLAR kümesinden biri
    amac: str                               # AMACLAR kümesinden biri
    yazili_izin: bool = False               # sahibinden yazılı izin var mı
    sozlesme_yasaklar: bool = False         # kullanım sözleşmesi tersine mühendisliği yasaklıyor mu
    kod_kopyalanacak: bool = False          # sonuçta kaynak kod ya da ikili dosya kopyalanacak mı
    satici_bildirim_programi: bool = False  # satıcının açık bildirim programı var mı

    def __post_init__(self):
        if self.lisans not in LISANSLAR:
            raise ValueError(
                f"Bilinmeyen lisans: {self.lisans!r}. Geçerli değerler: {sorted(LISANSLAR)}"
            )
        if self.amac not in AMACLAR:
            raise ValueError(
                f"Bilinmeyen amaç: {self.amac!r}. Geçerli değerler: {sorted(AMACLAR)}"
            )


def degerlendir(eylem: Eylem) -> tuple[Karar, str]:
    """Eylem için karar ve gerekçe döndürür.

    Kurallar sırayla uygulanır; ilk eşleşen kural kararı belirler.
    Kopyalama ve amaç kontrolleri lisans kontrolünden önce gelir.
    """
    if eylem.kod_kopyalanacak:
        return Karar.YAPMA, (
            "Sonuçta kod kopyalanacak. Kopyalama, lisans ve telif hakkı ihlali "
            "riskini doğrudan taşır; analiz ile kopyalama ayrı değerlendirilmelidir."
        )

    if eylem.yazili_izin:
        return Karar.SERBEST, (
            "Sahibinden yazılı izin var. İznin kapsamına ve koşullarına uyulmalıdır."
        )

    if eylem.amac in {"rekabet_klonlama", "oyun_avantaji"}:
        return Karar.YAPMA, (
            "Amaç rekabet üstünlüğü ya da taklit. Bu amaçla yapılan analiz kapsam "
            "dışıdır ve çoğu durumda kullanım sözleşmesini ihlal eder."
        )

    if eylem.satici_bildirim_programi:
        return Karar.SERBEST, (
            "Satıcının açık bildirim programı kapsamında. Programın kurallarına "
            "uyulmalı ve kapsam dışına çıkılmamalıdır."
        )

    if eylem.lisans in ACIK_LISANSLAR and not eylem.sozlesme_yasaklar:
        return Karar.SERBEST, (
            f"Lisans ({eylem.lisans}) analizi engellemiyor. Atıf ve lisans metninin "
            "korunması gibi lisans koşullarına uyulmalıdır."
        )

    # Bu kural birlikte çalışabilirlik ve güvenlik istisnasından (aşağıda) önce gelir.
    # Tam sözleşme yasağı olduğunda istisna uygulanmaz. Bkz. docs/degerlendirme.md.
    if eylem.sozlesme_yasaklar:
        return Karar.YAPMA, (
            "Kullanım sözleşmesi tersine mühendisliği yasaklıyor ve yazılı izin yok. "
            "Sözleşme yasağının geçerliliği yargı alanına göre değişebilir; yazılı "
            "izin alınmadan yapılmamalıdır."
        )

    if eylem.amac in {"birlikte_calisabilirlik", "guvenlik_arastirmasi"}:
        return Karar.KOSULLU, (
            "Dar amaçlı bir istisna söz konusu olabilir. Yerel hukuk ve sözleşme "
            "kontrol edilmeli, yalnızca amaca yetecek kadar bilgi çıkarılmalı ve "
            "sonuç rakip ürün için kullanılmamalıdır."
        )

    if eylem.lisans == "tescilli" and eylem.amac == "anlama":
        return Karar.KOSULLU, (
            "Kapalı lisanslı yazılım. Kullanım sözleşmesinde tersine mühendislik "
            "yasağı işaretlenmedi. Analiz yalnızca anlama amacıyla yapılıyorsa, "
            "sözleşme metni ve yerel hukuk kontrol edilmelidir."
        )

    if eylem.lisans == "bilinmiyor" and eylem.amac == "anlama":
        return Karar.KOSULLU, (
            "Lisans bilinmiyor. Lisans ve sözleşme metni bulunup kontrol edilmeden "
            "karar netleşmez; yazılı izin ya da hukuki görüş alınması gerekir."
        )

    return Karar.KOSULLU, (
        "Durum belirsiz. Yazılı izin ya da hukuki görüş alınması gerekir."
    )


def main(argv=None):
    import argparse

    parser = argparse.ArgumentParser(description="Tersine mühendislik etik karar desteği")
    parser.add_argument("--lisans", required=True, choices=sorted(LISANSLAR),
                        help="lisans kategorisi")
    parser.add_argument("--amac", required=True, choices=sorted(AMACLAR),
                        help="amaç kategorisi")
    parser.add_argument("--yazili-izin", action="store_true")
    parser.add_argument("--sozlesme-yasaklar", action="store_true")
    parser.add_argument("--kod-kopyalanacak", action="store_true")
    parser.add_argument("--satici-bildirim-programi", action="store_true")
    args = parser.parse_args(argv)

    eylem = Eylem(
        lisans=args.lisans,
        amac=args.amac,
        yazili_izin=args.yazili_izin,
        sozlesme_yasaklar=args.sozlesme_yasaklar,
        kod_kopyalanacak=args.kod_kopyalanacak,
        satici_bildirim_programi=args.satici_bildirim_programi,
    )
    karar, gerekce = degerlendir(eylem)
    print(f"Karar: {karar.value}")
    print(f"Gerekçe: {gerekce}")
    print("Not: Bu bir hukuki görüş değildir.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

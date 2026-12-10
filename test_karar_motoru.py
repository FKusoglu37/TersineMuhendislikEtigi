"""Karar motoru testleri: örnek senaryolar, sınır durumları ve girdi doğrulaması."""

import contextlib
import io
import unittest

from karar_motoru import Eylem, Karar, degerlendir, main


class SenaryoTestleri(unittest.TestCase):
    """Beş örnek senaryo, matristeki beklenen kararlarla eşleşmeli."""

    def test_senaryo1_acik_kaynak_hata_ayiklama_serbest(self):
        karar, _ = degerlendir(Eylem(lisans="mit", amac="anlama"))
        self.assertEqual(karar, Karar.SERBEST)

    def test_senaryo2_oyun_protokolu_bot_yapma(self):
        karar, _ = degerlendir(Eylem(
            lisans="tescilli", amac="oyun_avantaji", sozlesme_yasaklar=True))
        self.assertEqual(karar, Karar.YAPMA)

    def test_senaryo3_birlikte_calisabilirlik_kosullu(self):
        karar, _ = degerlendir(Eylem(lisans="tescilli", amac="birlikte_calisabilirlik"))
        self.assertEqual(karar, Karar.KOSULLU)

    def test_senaryo4_gpl_kodu_kapali_urunde_yapma(self):
        karar, _ = degerlendir(Eylem(
            lisans="gpl-3.0", amac="rekabet_klonlama", kod_kopyalanacak=True))
        self.assertEqual(karar, Karar.YAPMA)

    def test_senaryo5_bildirim_programi_varsa_serbest(self):
        karar, _ = degerlendir(Eylem(
            lisans="tescilli", amac="guvenlik_arastirmasi",
            sozlesme_yasaklar=True, satici_bildirim_programi=True))
        self.assertEqual(karar, Karar.SERBEST)

    def test_senaryo5_bildirim_programi_yoksa_kosullu(self):
        karar, _ = degerlendir(Eylem(lisans="tescilli", amac="guvenlik_arastirmasi"))
        self.assertEqual(karar, Karar.KOSULLU)


class SinirDurumuTestleri(unittest.TestCase):

    def test_kopyalama_izin_olsa_bile_yapma(self):
        # Kopyalama kontrolü önce gelir: izin var diye kod kopyalanmaz.
        karar, _ = degerlendir(Eylem(
            lisans="mit", amac="anlama", yazili_izin=True, kod_kopyalanacak=True))
        self.assertEqual(karar, Karar.YAPMA)

    def test_yazili_izin_sozlesme_yasagini_asar(self):
        karar, _ = degerlendir(Eylem(
            lisans="tescilli", amac="anlama", yazili_izin=True, sozlesme_yasaklar=True))
        self.assertEqual(karar, Karar.SERBEST)

    def test_sozlesme_yasagi_acik_lisansi_gecersiz_kilar(self):
        karar, _ = degerlendir(Eylem(
            lisans="mit", amac="anlama", sozlesme_yasaklar=True))
        self.assertEqual(karar, Karar.YAPMA)

    def test_bilinmeyen_lisans_belirsiz_kosullu(self):
        karar, _ = degerlendir(Eylem(lisans="bilinmiyor", amac="anlama"))
        self.assertEqual(karar, Karar.KOSULLU)

    def test_her_karar_bir_gerekce_dondurur(self):
        _, gerekce = degerlendir(Eylem(lisans="mit", amac="anlama"))
        self.assertTrue(gerekce.strip())


class KuralSiralamaTestleri(unittest.TestCase):
    """Sıralama kararlarını sabitler. Değiştirildiğinde bu testler bilerek kırılmalıdır."""

    def test_birlikte_calisabilirlik_tam_sozlesme_yasagi_yapma(self):
        # Sözleşme yasağı (sıra 6) birlikte çalışabilirlik istisnasından (sıra 7) önce gelir.
        # Gerekçe ve kapsam için docs/degerlendirme.md dosyasına bakın.
        karar, _ = degerlendir(Eylem(
            lisans="tescilli", amac="birlikte_calisabilirlik", sozlesme_yasaklar=True))
        self.assertEqual(karar, Karar.YAPMA)


class KosulluGerekceTestleri(unittest.TestCase):
    """Belirsiz durumların her biri kendi kuralı ve gerekçesiyle sonuçlanmalı."""

    def test_kapali_lisans_anlama_kendi_gerekcesiyle_kosullu(self):
        karar, gerekce = degerlendir(Eylem(lisans="tescilli", amac="anlama"))
        self.assertEqual(karar, Karar.KOSULLU)
        self.assertTrue(gerekce.startswith("Kapalı lisanslı yazılım"))

    def test_bilinmeyen_lisans_anlama_kendi_gerekcesiyle_kosullu(self):
        karar, gerekce = degerlendir(Eylem(lisans="bilinmiyor", amac="anlama"))
        self.assertEqual(karar, Karar.KOSULLU)
        self.assertTrue(gerekce.startswith("Lisans bilinmiyor"))


class GecersizGirdiTestleri(unittest.TestCase):

    def test_gecersiz_lisans_hata_verir(self):
        with self.assertRaises(ValueError):
            Eylem(lisans="mti", amac="anlama")

    def test_gecersiz_amac_hata_verir(self):
        with self.assertRaises(ValueError):
            Eylem(lisans="mit", amac="serbest_metin")

    def test_cli_gecersiz_lisans_cikis_kodu_2(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as cm:
                main(["--lisans", "mti", "--amac", "anlama"])
        self.assertEqual(cm.exception.code, 2)


if __name__ == "__main__":
    unittest.main()

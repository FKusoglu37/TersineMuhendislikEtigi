# Tersine mühendislik etiği: karar desteği

Bu araç, bir tersine mühendislik eyleminin lisans, izin, amaç ve kopyalama durumuna göre **serbest**, **koşullu** ya da **yapma** olarak değerlendirilmesine yardımcı olur. Her kararın bir gerekçesi vardır.

Araç bir hukuki görüş değildir ve hukuki danışmanlık yerine geçmez.

## Kurulum

Python 3.10 veya üzeri gerekir. Ek bir kütüphane kurulmaz.

## Kullanım

```bash
python karar_motoru.py --lisans mit --amac anlama
python karar_motoru.py --lisans tescilli --amac guvenlik_arastirmasi --satici-bildirim-programi
python karar_motoru.py --lisans gpl-3.0 --amac rekabet_klonlama --kod-kopyalanacak
```

Seçenekler:

- `--lisans`: `mit`, `apache-2.0`, `gpl-3.0`, `tescilli` ya da `bilinmiyor`
- `--amac`: `anlama`, `birlikte_calisabilirlik`, `guvenlik_arastirmasi`, `rekabet_klonlama`, `oyun_avantaji`
- `--yazili-izin`: sahibinden yazılı izin varsa
- `--sozlesme-yasaklar`: kullanım sözleşmesi tersine mühendisliği yasaklıyorsa
- `--kod-kopyalanacak`: sonuçta kaynak kod ya da ikili dosya kopyalanacaksa
- `--satici-bildirim-programi`: satıcının açık bildirim programı varsa

Tanımsız lisans ya da amaç değerleri hata verir ve çıkış kodu 2 döner.

## Testler

```bash
python -m unittest test_karar_motoru -v
```

Testler beş örnek senaryoyu, sınır durumlarını, sıralama kararını, belirsiz durumların gerekçelerini ve girdi doğrulamasını kapsar (17 test).

## Kombinasyon analizi

```bash
python kombinasyon_analizi.py
```

Betik, tüm girdi kombinasyonlarında (400) kararların dağılımını ve her kararı belirleyen kuralı sayar. Sonuçlar ve yorumları [docs/degerlendirme.md](docs/degerlendirme.md) dosyasındadır.

## Kurallar

Kurallar sırayla uygulanır ve ilk eşleşen kural kararı belirler:

1. Kod kopyalanacaksa: **yapma**. Yazılı izin olsa bile kopyalama analizden ayrı değerlendirilir.
2. Yazılı izin varsa: **serbest**.
3. Amaç rekabet üstünlüğü ya da taklitse: **yapma**.
4. Satıcının bildirim programı varsa: **serbest**.
5. Açık lisans varsa ve sözleşme yasaklamıyorsa: **serbest**.
6. Sözleşme yasaklıyorsa: **yapma**.
7. Birlikte çalışabilirlik ya da güvenlik amacı varsa ve sözleşme yasağı yoksa: **koşullu**.
8. Kapalı lisanslı yazılım, yalnızca anlama amacıyla: **koşullu**, sözleşme metninin kontrol edilmesi notu ile.
9. Lisansı bilinmeyen yazılım, yalnızca anlama amacıyla: **koşullu**, lisansın bulunması notu ile.

Kopyalama kontrolü lisans kontrolünden önce gelir. Bu nedenle açık lisanslı bir kodun kapalı bir ürüne kopyalanması da "yapma" sonucunu verir.

Kural 6, kural 7'den önce gelir. Bu nedenle tam sözleşme yasağı olduğunda birlikte çalışabilirlik istisnası uygulanmaz ve sonuç "yapma" olur. Bu, yargı alanı modele eklenene kadar korunan bilinçli bir tercihtir. Ayrıntılar [docs/degerlendirme.md](docs/degerlendirme.md) dosyasındadır.

## Sınırlılıklar

- Kurallar, etik karar matrisinin basitleştirilmiş halidir. Gerçek hukuki durumlar daha karmaşıktır.
- Yargı alanı dikkate alınmaz. Sözleşme yasağının geçerliliği ülkeden ülkeye değişir.
- Lisans ve amaç kategorileri sabit değerlerle sınırlıdır. Serbest metin girişi desteklenmez.
- Sözleşme yasağı yalnızca evet ya da hayır olarak alınır. Sözleşme bilinmiyorsa "yasak yok" girildiğinde açık lisanslı yazılım için sonuç serbest olur. Bu durumda sözleşme metni ayrıca kontrol edilmelidir.
- Lisans metinlerinin ve kararların güncel sürümleri ayrıca kontrol edilmelidir.

## Kaynaklar

Kaynakça [KAYNAKLAR.md](KAYNAKLAR.md) dosyasındadır.

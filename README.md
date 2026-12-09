# Tersine mühendislik etiği: karar desteği

Bu araç, bir tersine mühendislik eyleminin lisans, izin, amaç ve kopyalama durumuna göre
**serbest**, **koşullu** ya da **yapma** olarak değerlendirilmesine yardımcı olur. Her kararın bir gerekçesi vardır.

Araç bir hukuki görüş değildir. Etik karar matrisinin çalıştırılabilir uygulamasıdır ve hukuki danışmanlık yerine geçmez.

## Kurulum

Python 3.9 veya üzeri gerekir. Ek bir kütüphane kurulmaz.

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

## Testler

```bash
python -m unittest test_karar_motoru -v
```

Testler beş örnek senaryoyu ve sınır durumlarını kapsar. Beklenen sonuçlar:

| Senaryo | Beklenen karar |
|---|---|
| 1. Açık kaynak kodu hata ayıklama | serbest |
| 2. Oyun protokolü ile bot yazma | yapma |
| 3. Birlikte çalışabilirlik için arayüz analizi | koşullu |
| 4. GPL kodunu kapalı üründe kullanma | yapma |
| 5. Güvenlik açığı bildirimi | serbest (bildirim programı varsa), koşullu (yoksa) |

## Kurallar

Kurallar sırayla uygulanır ve ilk eşleşen kural kararı belirler:

1. Kod kopyalanacaksa: **yapma**. Yazılı izin olsa bile kopyalama analizden ayrı değerlendirilir.
2. Yazılı izin varsa: **serbest**.
3. Amaç rekabet üstünlüğü ya da taklitse: **yapma**.
4. Satıcının bildirim programı varsa: **serbest**.
5. Açık lisans varsa ve sözleşme yasaklamıyorsa: **serbest**.
6. Sözleşme yasaklıyorsa: **yapma**.
7. Birlikte çalışabilirlik ya da güvenlik amacı varsa: **koşullu**.
8. Diğer durumlarda: **koşullu**, belirsizlik notu ile.

Sıralama önemlidir. Kopyalama kontrolü lisans kontrolünden önce gelir; bu nedenle açık lisanslı bir kodun
kapalı bir ürüne kopyalanması da "yapma" sonucunu verir.

## Sınırlılıklar

- Kurallar, etik karar matrisinin basitleştirilmiş halidir. Gerçek hukuki durumlar daha karmaşıktır.
- Yargı alanı dikkate alınmaz. Sözleşme yasağının geçerliliği ülkeden ülkeye değişir.
- Amaç ve lisans kategorileri sabit değerlerle sınırlıdır; serbest metin girişi desteklenmez.
- Lisans metinlerinin güncel sürümleri ayrıca kontrol edilmelidir.

## Kaynaklar

Kaynakça `KAYNAKLAR.md` dosyasındadır.

## Lisans

Bu proje MIT lisansı ile dağıtılır. Ayrıntılar için `LICENSE` dosyasına bakın.

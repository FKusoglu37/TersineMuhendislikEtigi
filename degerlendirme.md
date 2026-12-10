# Değerlendirme

Bu belge, karar motorunun kurallarının beklenen davranışla ne ölçüde uyuştuğunu ve kuralların girdi uzayında nasıl dağıldığını açıklar. Sayılar `kombinasyon_analizi.py` betiğinden gelir ve yeniden üretilebilir.

## Beklenen davranış

Çalışmanın dayandığı metin üç beklenti ortaya koyar. Açık lisanslı kodun analizi serbesttir. Sözleşmeyle yasaklanmış kapalı sistemlerde yazılı izin olmadan işlem yapılmaz. Kopyalama, analizden ayrı bir hak ihlali olarak değerlendirilir. Metin ayrıca beş örnek senaryo verir. Bu senaryoların kararları aşağıda karşılaştırılmıştır.

| Senaryo | Beklenen karar | Girdiler | Kod sonucu | Durum |
|---|---|---|---|---|
| 1. Açık kaynak kodu hata ayıklama | serbest | mit, anlama | serbest | Uyumlu |
| 2. Oyun protokolü ile bot | yapma | tescilli, oyun_avantaji, sözleşme yasağı | yapma | Uyumlu |
| 3. Birlikte çalışabilirlik için arayüz analizi | koşullu | tescilli, birlikte_calisabilirlik, sözleşme yasağı yok | koşullu | Uyumlu |
| 4. GPL kodunun kapalı üründe kopyalanması | yapma | gpl-3.0, rekabet_klonlama, kopyalama | yapma | Uyumlu |
| 5. Güvenlik açığı bildirimi | program varsa serbest, yoksa önce izin | tescilli, guvenlik_arastirmasi, bildirim programı var ya da yok | serbest ya da koşullu | Uyumlu |

Metin senaryo 3'te sözleşmeyi "sınırlı" olarak tanımlar, yani tam bir yasak olarak değil. Bu nedenle senaryo 3 girdisinde sözleşme yasağı işaretlenmez. Beş senaryonun tamamı metinde verilen girdilerle beklenen sonucu üretir. Tam sözleşme yasağı durumundaki karar ayrıca ele alınmıştır (bkz. aşağıdaki "Tam sözleşme yasağında birlikte çalışabilirlik" bölümü).

## Kural dağılımı

Tüm girdi kombinasyonları: 5 lisans, 5 amaç ve dört ikili bayrak (yazılı izin, sözleşme yasağı, kod kopyalanacak, bildirim programı). Toplam 400 kombinasyon.

| Karar | Sayı | Oran |
|---|---|---|
| yapma | 255 | %63,8 |
| serbest | 139 | %34,8 |
| koşullu | 6 | %1,5 |

Kararı belirleyen kural:

| Kural | Kombinasyon sayısı |
|---|---|
| 1. Kopyalama | 200 |
| 2. Yazılı izin | 100 |
| 3. Rekabet ya da oyun amacı | 40 |
| 4. Bildirim programı | 30 |
| 5. Açık lisans | 9 |
| 6. Sözleşme yasağı | 15 |
| 7. Birlikte çalışabilirlik ya da güvenlik istisnası | 4 |
| 8. Kapalı lisans, anlama amacı | 1 |
| 9. Bilinmeyen lisans, anlama amacı | 1 |
| 10. Varsayılan (ulaşılmaz) | 0 |

## Tam sözleşme yasağında birlikte çalışabilirlik

Çalışma metninde iki kural çakışır. Genel kural, yasak varsa yazılı izin alınmadan işlem yapılmayacağını söyler. Senaryo 3 ise birlikte çalışabilirlik istisnası nedeniyle koşullu sonucunu verir. Senaryo 3, sözleşmeyi "sınırlı" olarak tanımladığı için iki kural aslında farklı durumlara bakar. Ancak tam bir sözleşme yasağı olduğunda çakışma ortaya çıkar.

Kod, tam sözleşme yasağında genel kuralı uygular ve sonuç yapmadır. Bu, dört kombinasyonu kapsar: lisansı tescilli ya da bilinmeyen, yazılı izni ve kopyalaması olmayan, amacı birlikte çalışabilirlik ya da güvenlik araştırması olan durumlar.

Bu tercihin nedeni, modelin yargı alanını bilmemesidir. Metin, AB Bilgisayar Programları Direktifi'nin çözümleme hükümlerine aykırı sözleşme hükümlerini geçersiz saydığını belirtir. ABD'de ise Bowers v. Baystate kararında bir tersine mühendislik yasağının uygulanabilir bulunduğu aktarılır. Hangi yargı alanının geçerli olduğu girdiye eklenmediği sürece en muhafazakâr sonuç kullanılır.

Bu karar değiştirilirse kural 6 ile kural 7'nin sırası değişmeli ve `test_birlikte_calisabilirlik_tam_sozlesme_yasagi_yapma` testi güncellenmelidir. Çalışma metnindeki senaryo 3 ile genel kural arasındaki çelişki de metinde giderilmelidir.

## Bulgular

**Yazılı izin, kopyalama dışındaki kuralların önüne geçer.** Kopyalama olmadan yazılı izin verilen 100 kombinasyonun tamamı serbest sonucu verir. Bu, rekabet ya da oyun amacı için de geçerlidir. İzni veren taraf kendi kodu üzerinde yetkilidir. Ancak "oyun avantajı" gibi bir amacın izinle serbest hale gelmesi, izin belgesinin kapsamının okunmasını gerektirir. Kod izin kapsamını kontrol etmez.

**Lisans türü tek başına nadiren belirleyicidir.** Açık lisans kuralı yalnızca 9 kombinasyonda karar verir. Kararların büyük kısmı kopyalama (200) ve yazılı izin (100) bilgisinden gelir.

**Kapalı lisanslı yazılımın yalnızca anlama amacıyla incelenmesi kendi kuralıyla ele alınır.** Gerekçe, sözleşme metninin ve yerel hukukun kontrol edilmesini ister. Bilinmeyen lisanslı aynı durum ayrı bir kuraldır. Her ikisinin sonucu koşullu.

**Koşullu oranının düşük olması belirsizliğin az olduğunu göstermez.** 400 kombinasyonun 6'sı koşullu çıkar. Bunların 4'ü istisna kuralından, 2'si kapalı ve bilinmeyen lisanslı anlama durumlarından gelir. Diğer kombinasyonların çoğu bayraklar yüzünden daha önceki kurallarda karara bağlanır. Belirsizliği ifade eden asıl girdi, sözleşme yasağının ikili olmasıdır (bkz. çıkarım 2).

**Bildirim programı sözleşme yasağının önüne geçer.** Bu, 30 kombinasyonda karar belirleyen bir kuraldır. Senaryo 5 ile uyumludur. Yine de bu bir tasarım tercihidir ve README'de açıkça belirtilmiştir.

## Sınırlılıklar

- Girdi altı alanla sınırlıdır. Dört bayrak ikilidir, gerçek durumlar ise ara değerler içerebilir.
- Sözleşme yasağı yalnızca evet ya da hayır olarak alınır. "Sözleşme metni incelenmedi" ya da "bilinmiyor" durumu girilemez.
- Yargı alanı modelde yoktur. Aynı girdi farklı ülkelerde farklı sonuç doğurabilir.
- Amaç kategorileri geniştir. "Anlama" gibi bir kategori farklı niyetleri aynı kapsamda toplar.
- Kural adları, gerekçe metninin ilk cümlesinden eşleştirilir. Gerekçe metinleri değiştirilirse `kombinasyon_analizi.py` de güncellenmelidir.
- Kaynakçadaki sayfa aralıkları ve DOI'ler yayım öncesinde yeniden kontrol edilmelidir. Ayrıntılar `KAYNAKLAR.md` dosyasındadır.
- Sayılar kuralların davranışını gösterir. Gerçek dünyadaki durumların dağılımını göstermez.

## Çıkarımlar

**Çıkarım 1.** Model lisans metninden çok eylemin kapsamına dayanır. Kopyalama ve yazılı izin kuralları 300 kombinasyonda karar belirlerken, açık lisans kuralı yalnızca 9 kombinasyonda karar belirler. Bir tersine mühendislik kararında asıl soru, neyin kopyalandığı ve kimin izin verdiğidir. Lisans metni bu sorunun yanında ikincil kalır.

**Çıkarım 2.** Modelin belirsizliği ifade etme kapasitesi, sözleşme yasağının ikili olmasıyla sınırlıdır. "Sözleşmede yasak yok" ile "sözleşme bilinmiyor" aynı girdiyle temsil edilir. Bu, somut bir risk doğurur. Açık lisanslı bir yazılımda sözleşme durumu bilinmiyorsa ve girdi yanlışlıkla "yasak yok" olarak verilirse, sonuç serbest olur. Oysa bir hizmet ya da platform sözleşmesi ek yasaklar getirebilir. Bu sınır, sonraki sürümde sözleşme yasağının üç durumlu (evet, hayır, bilinmiyor) bir girdi olmasıyla giderilebilir.

## Sürüm notları

- Lisans değeri artık doğrulanır. Tanımsız bir lisans hata verir ve çıkış kodu 2 döner.
- Kapalı lisanslı yazılımın anlama amacıyla incelenmesi ve bilinmeyen lisanslı durumlar kendi kurallarına ayrıldı. Sonuçlar değişmedi.
- Tam sözleşme yasağında birlikte çalışabilirlik sonucu yapma olarak korundu ve belgelendi.

Bu değerlendirme bir hukuki görüş değildir.

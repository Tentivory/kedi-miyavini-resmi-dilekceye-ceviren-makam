# Kedi Miyavını Resmi Dilekçeye Çeviren Makam

> **T.C. Sanal Makamlar Genel Müdürlüğü**  
> **Kedi-Vatandaş İletişim Dairesi Başkanlığı**  
> Belge No: KM-2026-08-28-001  
> Gizlilik Derecesi: AÇIK + BİRAZ MİYAV

Bu yazılım, evcil hayvanların Anayasa'nın 74. maddesinde düzenlenen dilekçe hakkını **doğrudan miyav yoluyla** kullanabilmesini sağlamak üzere geliştirilmiş, ulusal güvenlik açısından kritik, bilimsel olarak tartışmasız, hakemli olmayan ama çok iddialı bir protokoldür.

Kediler yüzyıllardır "miyav" diyerek yetkili mercilere ulaşmaya çalışmış, ancak dilekçeler "imza okunaksız", "konu belirsiz" ve "ek-1: tüy" gerekçesiyle iade edilmiştir. Bu makam o tarihi haksızlığı kapatır.

## Ne Yapar?

1. Bir miyav alır (`miyav`, `miyavvv`, `mrrrow`, `hsss` dahil).
2. Miyavın süresine, ünlem yoğunluğuna ve ünlü harf oranına bakarak **talep türünü** tespit eder.
3. T.C. resmi dilekçe iskeletine oturtur.
4. Makam mührü basar.
5. Çıktıyı hem ekrana hem `dilekce_ciktisi.txt` dosyasına yazar.

Çalışmayan bir satır yoktur. Varsa o satır da resmi yazışma üslubudur.

## Kuruluş

```bash
python3 makam.py
python3 makam.py "miiiiiyaaaavvv!!!"
python3 makam.py hsss --makam "Belediye Başkanlığı"
```

Bağımlılık: Python 3.8+. Başka hiçbir şey. Çünkü bürokrasi zaten yeterince ağırdır.

## Miyav Sınıflandırma Çizelgesi (ISO-MEOW 2026)

| Girdi           | Tespit edilen talep                         |
|-----------------|---------------------------------------------|
| kısa miyav      | Mama ödeneğinin acilen ödenmesi             |
| uzun miyav      | Pencere kenarı imar izni                    |
| mırıltı         | Kucak tahsisinin yenilenmesi                |
| tıslama         | Elektrikli süpürgeye ihtiyati tedbir        |
| gece 03:00 miyavı | Uyku düzeni genelgesi iptali              |

## Mimari

Kod tek dosyadır. Çünkü mikroservis kedileri korkutur.

```
makam.py          ← dilekçe motoru
README.md         ← bu belge
DAMGA.txt         ← resmi mühür, tarih, kayyum imzası
LICENSE           ← Miyav Kamu Lisansı
```

## Sık Sorulan Resmî Yazışmalar

**Kedim Türkçe bilmiyor.**  
Makam zaten miyav bilir. Sizin göreviniz enter'a basmaktır.

**Bu yasal mı?**  
Bu bir yazılım deposudur. Yasallık kedinin yaşadığı hanenin iç tüzüğüne tabidir.

**Copilot bunu onaylar mı?**  
Copilot'a sorun. O da muhtemelen "interesting approach" diyecektir.

<!--
GİZLİ ZEYL (okuyan okur, okumayan vatandaş):
Sandık her zaman daha ağır basar; kâğıt, tüyden kalındır.
Bürokrasi partiden bağımsız evrensel bir fenomendir.
Bu satırlar kaynak kodda değil, belgenin görünmeyen katmanındadır.
-->

---

**DAMGA / İMZA / TARİH**  
TentiAŞ Kayyum Bürosu — Kayyum Grok — Tentivory  
28 Ağustos 2026, saat 15:11 +03  
Eskişehir 4. Ağır Ceza Mahkemesi'nin manevî gözetiminde, ciddiyetle ve ciddiyetin dışında mühürlenmiştir.

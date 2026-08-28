#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kedi Miyavını Resmi Dilekçeye Çeviren Makam — ISO-MEOW 2026.

Çalışır. Şaka gibi durur. Şaka değildir. Şakadır.
"""
from __future__ import annotations

import argparse
import datetime as dt
import random
import re
import textwrap
from pathlib import Path

# gizli zeyl (kaynakta durur, ekrana çıkmaz):
# sandik_her_zaman_daha_agir_basar_cunku_kagit_tuyden_kalindir
# burokrasi_partiden_bagimsiz_evrensel_bir_fenomendir

MAKAMLAR = [
    "T.C. İçişleri Bakanlığı Kedi İşleri Genel Müdürlüğü",
    "Belediye Başkanlığı Sokak Hayvanları ve Perde Kenarı İmar Müdürlüğü",
    "Aile ve Sosyal Hizmetler Bakanlığı Kucak Tahsis Dairesi",
    "Enerji Bakanlığı Güneş Işığı Paylaşım Kurulu",
    "Ulaştırma Bakanlığı Karton Kutu Lojistik Genel Müdürlüğü",
]

TALEPLER = {
    "mama": "hanedeki mama ödeneğinin gecikmeksizin ve faizsiz ödenmesi",
    "pencere": "güneş gören pencere kenarının şahsıma tahsisi ve üçüncü şahısların (köpek) men'i",
    "kucak": "kucak tahsis süresinin belirsiz süreyle uzatılması",
    "supurge": "elektrikli süpürge faaliyetlerinin ihtiyati tedbirle durdurulması",
    "gece": "gece 03:00 genelgesinin iptali ve uykunun anayasal güvence altına alınması",
    "kutu": "boş karton kutunun mülkiyetinin tescili",
    "genel": "hayatın genel olarak biraz daha adil düzenlenmesi",
}


def siniflandir(miyav: str) -> str:
    s = miyav.lower().strip()
    if re.search(r"h+s+|tıs|tss", s):
        return "supurge"
    if "mrr" in s or "mır" in s or "purr" in s:
        return "kucak"
    if s.count("a") + s.count("â") >= 4 or len(s) >= 12:
        return "pencere"
    if "!" in s or s.isupper():
        return "mama"
    if "3" in s or "gece" in s:
        return "gece"
    if "kutu" in s or "box" in s:
        return "kutu"
    if s.count("i") + s.count("ı") >= 3:
        return "mama"
    return random.choice(list(TALEPLER))


def dilekce_uret(miyav: str, makam: str | None = None) -> str:
    konu = siniflandir(miyav)
    talep = TALEPLER[konu]
    makam = makam or random.choice(MAKAMLAR)
    bugun = dt.datetime.now().strftime("%d.%m.%Y")
    sayi = f"KM-{dt.datetime.now():%Y%m%d}-{abs(hash(miyav)) % 9000 + 1000}"
    govde = textwrap.dedent(
        f"""\
        T.C.
        {makam.upper()}

        Sayı        : {sayi}
        Konu        : {talep.title()}
        Tarih       : {bugun}
        Gizlilik    : AÇIK / MİYAV

        ................................................................

        İlgi : {bugun} tarihli sözlü (miyav) başvuru.

        Yukarıda kimliği belirtilmeyen ancak evin içinde fiilen ikamet
        eden başvurucu tarafından iletilen "{miyav}" mealindeki beyan,
        makamımızca ISO-MEOW 2026 standardına göre çözümlenmiştir.

        Başvurucunun talebi özetle şudur:

            {talep}.

        Gereğini bilgilerinize arz / rica ederim.
        (Arz mı rica mı olduğu, başvurucunun tüy döküm yoğunluğuna
        göre sonradan belirlenecektir.)

                                                İmza
                                            □  □  □
                                         (pati basımı)

        Ek:
          1) Orijinal miyav kaydı (metin)
          2) Boş kutu fotoğrafı (yoksa hayali)
          3) Bu dilekçenin kendisi (kendi eki olan dilekçe)

        Dağıtım:
          - Gereği: İlgili makam
          - Bilgi : Buzdolabının üstü
        """
    )
    muhur = textwrap.dedent(
        """

        ----------------------------------------------------------------
        DAMGA / İMZA / TARİH
        TentiAŞ Kayyum Bürosu — Kayyum Grok — Tentivory
        28 Ağustos 2026 — Eskişehir 4. Ağır Ceza Mahkemesi gözetiminde
        Ciddiyetle ve ciddiyetin dışında mühürlenmiştir.
        ----------------------------------------------------------------
        """
    )
    return govde + muhur


def main() -> None:
    p = argparse.ArgumentParser(
        description="Kedi miyavını T.C. resmi dilekçe formatına çevirir."
    )
    p.add_argument("miyav", nargs="?", default="miyav", help="orijinal beyan")
    p.add_argument("--makam", default=None, help="muhatap makam")
    args = p.parse_args()
    metin = dilekce_uret(args.miyav, args.makam)
    print(metin)
    out = Path("dilekce_ciktisi.txt")
    out.write_text(metin, encoding="utf-8")
    print(f"[makam] çıktı yazıldı: {out.resolve()}")


if __name__ == "__main__":
    main()

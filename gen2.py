"""
BabyCo - gen2.py
=================
OVDE MENJAJ CENE. Posle pokretanja skript upisuje cene u sve HTML fajlove.

Pokretanje:
  python gen2.py

"""

import os
import re

BASEDIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# CENE — MENJAJ OVDE
# ============================================================
CENE = {
    1:  7990,   # Hranilica 2 u 1
    2:  5490,   # Maltex/Tega/Keeper stalak za kadicu
    3:  2990,   # Drina stalak za kadicu
    4:  1790,   # Drina kadica
    5:   790,   # Kupko – podloga za kupanje
    6:  4990,   # Komplet Drina (stalak + kadica + kupko)
    7:  1090,   # Nosac baldahina za krevetac
    8:  5690,   # Komplet Maltex (stalak + kadica + kupko)
    9:  1690,   # Maltex kadica 100 cm
    10: 2990,   # Tvrda podloga za presvlacanje 78x50
    11: 2190,   # Meka podloga za presvlacanje 78x50
    12: 3390,   # Baldahin za krevetac Tri drugara
    13: 5390,   # Nosiljka za bebu Tri drugara
    14: 3690,   # Baldahin za krevetac Tri drugara u Parizu
}
# ============================================================

LAT_NAMES = {
    1:  "Hranilica 2 u 1",
    2:  "Maltex/Tega/Keeper stalak za kadicu",
    3:  "Drina stalak za kadicu",
    4:  "Drina kadica",
    5:  "Kupko – podloga za kupanje",
    6:  "Komplet Drina – stalak, kadica i kupko",
    7:  "Nosač baldahina za krevetac",
    8:  "Komplet Maltex – stalak, kadica i kupko",
    9:  "Maltex kadica 100 cm",
    10: "Tvrda podloga za presvlačenje 78×50 cm",
    11: "Meka podloga za presvlačenje 78×50 cm",
    12: "Baldahin za krevetac Tri drugara",
    13: "Nosiljka za bebu Tri drugara",
    14: "Baldahin za krevetac Tri drugara u Parizu",
}

CYR_NAMES = {
    1:  "Хранилица 2 у 1",
    2:  "Maltex/Tega/Keeper сталак за кадицу",
    3:  "Дрина сталак за кадицу",
    4:  "Дрина кадица",
    5:  "Купко – подлога за купање",
    6:  "Комплет Дрина – сталак, кадица и купко",
    7:  "Носач балдахина за креветац",
    8:  "Комплет Maltex – сталак, кадица и купко",
    9:  "Maltex кадица 100 cm",
    10: "Тврда подлога за пресвлачење 78×50 cm",
    11: "Мека подлога за пресвлачење 78×50 cm",
    12: "Балдахин за креветац Три другара",
    13: "Носиљка за бебу Три другара",
    14: "Балдахин за креветац Три другара у Паризу",
}

SLUG_MAP = {
    1:  'hranilica-2u1',
    2:  'maltex-tega-keeper-stalak-za-kadicu',
    3:  'drina-stalak-za-kadicu',
    4:  'drina-kadica',
    5:  'kupko-podloga-za-kupanje',
    6:  'komplet-drina-stalak-kadica-kupko',
    7:  'nosac-baldahina-za-krevetac',
    8:  'komplet-maltex-stalak-kadica-kupko',
    9:  'maltex-kadica-100cm',
    10: 'tvrda-podloga-za-presvlacanje-78x50',
    11: 'meka-podloga-za-presvlacanje-78x50',
    12: 'baldahin-za-krevetac-tri-drugara',
    13: 'nosiljka-za-bebu-tri-drugara',
    14: 'baldahin-za-krevetac-tri-drugara-u-parizu',
}

def apply_prices():
    html_files = [f for f in os.listdir(BASEDIR) if f.endswith('.html')]
    total_changed = 0

    for pid, new_price in CENE.items():
        lat_name = LAT_NAMES[pid]
        cyr_name = CYR_NAMES[pid]
        slug = SLUG_MAP[pid]
        changed = 0

        for fname in html_files:
            fpath = os.path.join(BASEDIR, fname)
            with open(fpath, encoding="utf-8") as f:
                content = f.read()
            original = content

            # Lat naziv
            content = re.sub(
                rf'("name":\s*"{re.escape(lat_name)}"[^}}]*?"price":\s*)\d+',
                rf'\g<1>{new_price}', content
            )
            # Cyr naziv
            content = re.sub(
                rf'("name":\s*"{re.escape(cyr_name)}"[^}}]*?"price":\s*)\d+',
                rf'\g<1>{new_price}', content
            )
            # Schema.org price u product fajlu
            if fname == slug + '.html':
                content = re.sub(
                    r'("priceCurrency":"RSD","price":")[^"]+(")',
                    rf'\g<1>{new_price}\2', content
                )
                content = re.sub(r'Cena \d+ RSD', f'Cena {new_price} RSD', content)

            if content != original:
                with open(fpath, 'w', encoding="utf-8") as f:
                    f.write(content)
                changed += 1

        if changed:
            print(f"  [{pid:2d}] {lat_name:<45} -> {new_price} RSD  ({changed} fajlova)")
        total_changed += changed

    return total_changed

if __name__ == "__main__":
    print("BabyCo — Upisujem cene u HTML fajlove...\n")
    n = apply_prices()
    print(f"\nGotovo. Izmenjeno ukupno {n} fajlova.")
    print("Sada: git add . && git commit -m \"Promena cena\" && git push")

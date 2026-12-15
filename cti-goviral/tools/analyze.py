#!/usr/bin/env python3
"""CTI GoViral - lit un CSV de Reels et affiche, pour chacun, les vues par rapport à la médiane du compte.

Usage : python analyze.py mes-reels.csv
Colonnes obligatoires : reel_id, views. Les autres (reach, shares, saves, likes, comments,
profile_visits, follows) servent à calculer des ratios quand elles existent.
Aucune dépendance : Python 3 seul. Rien n'est envoyé nulle part.
"""
import csv
import statistics
import sys


def num(row, key):
    try:
        return float(str(row.get(key, "")).replace(" ", "").replace(",", "."))
    except ValueError:
        return None


def ratio(a, b):
    return f"{a / b * 100:.2f} %" if a is not None and b else "-"


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        sample = f.read(2048)
        f.seek(0)
        delim = ";" if sample.count(";") > sample.count(",") else ","
        rows = list(csv.DictReader(f, delimiter=delim))
    if not rows or "reel_id" not in rows[0] or "views" not in rows[0]:
        sys.exit("Le CSV doit avoir au minimum les colonnes reel_id et views.")
    views = [v for v in (num(r, "views") for r in rows) if v is not None]
    if len(views) < 5:
        print(f"Seulement {len(views)} Reel(s) : échantillon trop petit pour conclure quoi que ce soit. Résultats donnés à titre indicatif.\n")
    median = statistics.median(views) if views else 0
    print(f"{len(rows)} Reels, vues médianes : {median:,.0f}\n".replace(",", " "))
    print(f"{'reel':<24}{'vues':>10}{'x médiane':>11}{'partages/portée':>17}{'sauv./portée':>14}{'abo/visites':>13}")
    for r in sorted(rows, key=lambda r: -(num(r, "views") or 0)):
        v, reach = num(r, "views"), num(r, "reach")
        mult = f"{v / median:.1f}x" if v is not None and median else "-"
        print(f"{str(r['reel_id'])[:23]:<24}{(v or 0):>10.0f}{mult:>11}"
              f"{ratio(num(r, 'shares'), reach):>17}{ratio(num(r, 'saves'), reach):>14}"
              f"{ratio(num(r, 'follows'), num(r, 'profile_visits')):>13}")
    print("\nLecture : 3x et plus = le Reel a battu son jour normal ; sous 1,5x = jour normal. "
          "C'est un indice, pas une preuve : un seul Reel ne fait pas une tendance.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])

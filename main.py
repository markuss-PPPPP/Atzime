import csv
def ieladet_pasutijumus(fails):
    with open(fails,"r",encoding="utf-8",newline="") as f:
        lasitajs = csv.DictReader(f)
        for sort in lasitajs:
            daudzums = int(sort["audzums"])
            cena = float(sort["cena"])
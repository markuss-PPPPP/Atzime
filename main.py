import csv

def ieladet_pasutijumus(fails):
    pasutijumi = []
    with open(fails, "r", encoding="utf-8", newline="") as f:
        lasitajs = csv.DictReader(f, delimiter=";")
        for sort in lasitajs:
            sort["daudzums"] = int(sort["daudzums"])
            sort["cena_eur"] = float(sort["cena_eur"])
            pasutijumi.append(sort)
    return pasutijumi
    
rezultats = ieladet_pasutijumus("pasutijumi.csv")

for pasutijums in rezultats:
    print(pasutijums)

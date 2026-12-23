import csv
import os

def comparar_ncm():

    dicts = []

    with open("NCMS-RS.csv", mode='r', newline='', encoding='utf-8') as f:
        next(f)
        reader = csv.reader(f, delimiter=';')
        items_st_rs = [row[0] for row in reader]

    with open("NCMS-produtos.csv", mode='r', newline='', encoding='utf-8') as f:
        next(f)
        reader = csv.reader(f, delimiter=';')
        items_produtos = [row[0] for row in reader]

    for i in items_produtos:
        if i in items_st_rs:
            dict = {"NCM": "'" + i, "ST": "Sim"}
        else:
            dict = {"NCM": "'" + i, "ST": "Não"}
        dicts.append(dict)

    with open("Resultado.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["NCM", "ST"], delimiter=";")
        writer.writeheader()
        writer.writerows(dicts)

if __name__ == "__main__":
    path = os.path.dirname(os.path.realpath(__file__))
    os.chdir(path)
    comparar_ncm()
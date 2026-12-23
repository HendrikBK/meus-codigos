# Importar bibliotecas necessárias
from xml.etree import ElementTree as Xet
import os
import csv
import tkinter as tk
import pyexcel
from datetime import datetime

def somar_total_difal(file):
    total_difal = 0

    CFOPS = ["6101", "6102"]
    
    tree = Xet.parse(file)
    root = tree.getroot()

    for elem in tree.iter():
        tag_elements = elem.tag.split("}")
        
        # Remover namespaces e atributos
        elem.tag = tag_elements[1]
        elem.attrib.clear()

    # Liste os produtos
    itens = root.findall(".//det")
    # Itera todos os produtos achados
    for i in itens:
        if i.find(".//pICMS") is not None:
            aliquota = i.find(".//pICMS").text
            if aliquota.startswith("4.0") and i.find(".//CFOP").text in CFOPS :
                total_difal += float(i.find(".//vProd").text)

    if total_difal > 0:
        numero = root.find(".//nNF").text
        valor_difal = total_difal * 0.13
        data = root.find(".//dhEmi").text.split("T")[0].split("-")
        data = data[2] + "/" + data[1] + "/" + data[0]
        dict = {"Nota": numero, "Data": data, "BC Difal": str(total_difal).replace(".", ","), "DIFAL": str(valor_difal).replace(".", ",")}
        return dict
    else:
        return False

if __name__ == "__main__":

    # Obter o diretório que guarda os arquivos XML
    path = os.path.dirname(os.path.realpath(__file__))
    # Mude o diretório para onde estão os XMLS
    os.chdir(path)
    files = os.listdir(path)

    dicts = []

    for f in files:
        if f.endswith(".xml"):
            if isinstance(somar_total_difal(f), dict):
                dicts.append(somar_total_difal(f))

    headers = ["Nota", "Data", "BC Difal", "DIFAL"]

    with open("Dados.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers, delimiter=";")
        writer.writeheader()
        writer.writerows(dicts)
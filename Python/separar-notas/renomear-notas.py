# Importar bibliotecas necessárias
from xml.etree import ElementTree as Xet
import os
import csv
import tkinter as tk
import pyexcel
from datetime import datetime
import shutil

def verificar_tipo_nota(file):
    tree = Xet.parse(file)
    root = tree.getroot()

    for elem in tree.iter():
        tag_elements = elem.tag.split("}")
        
        # Remover namespaces e atributos
        elem.tag = tag_elements[1]
        elem.attrib.clear()

    if root.tag == "nfeProc":
        return "NFe"
    elif root.tag == "NFSe":
        return "NFSe"
    else:
        return "OTHER"

def renomear_nfse(file):
    tree = Xet.parse(file)
    root = tree.getroot()
    
    for elem in tree.iter():
        tag_elements = elem.tag.split("}")
        
        # Remover namespaces e atributos
        elem.tag = tag_elements[1]
        elem.attrib.clear()

    nome_arquivo = ""

    numero = ""
    nome = ""
    data = ""

    if root.find(".//nNFSe") is not None:
        numero = root.find(".//nNFSe").text
    else:
        numero = "ERRNUM"

    if root.find(".//emit/xNome") is not None:
        nome = root.find(".//emit/xNome").text.replace("/", "")
    else:
        nome = "ERRNOM"

    if root.find(".//dhProc") is not None:
        data = root.find(".//dhProc").text.split("T")[0]
        data_objeto = datetime.strptime(data, "%Y-%m-%d")
        data = data_objeto.strftime("%d.%m.%Y")
    else:
        data = "ERRDAT"

    nome_arquivo = "NFSe " + numero + " " + nome + " " + data + ".xml"
    
    shutil.copy(file, nome_arquivo)

def renomear_nfe(file):
    tree = Xet.parse(file)
    root = tree.getroot()
    
    for elem in tree.iter():
        tag_elements = elem.tag.split("}")
        
        # Remover namespaces e atributos
        elem.tag = tag_elements[1]
        elem.attrib.clear()

    nome_arquivo = ""

    numero = ""
    nome = ""
    data = ""

    if root.find(".//nNF") is not None:
        numero = root.find(".//nNF").text
    else:
        numero = "ERRNUM"

    if root.find(".//emit/xNome") is not None:
        nome = root.find(".//emit/xNome").text
    else:
        nome = "ERRNOM"

    if root.find(".//dhEmi") is not None:
        data = root.find(".//dhEmi").text.split("T")[0]
        data_objeto = datetime.strptime(data, "%Y-%m-%d")
        data = data_objeto.strftime("%d.%m.%Y")
    else:
        data = "ERRDAT"

    nome_arquivo = "NFe " + numero + " " + nome + " " + data + ".xml"

    shutil.copy(file, nome_arquivo)
    os.remove(file)

def excluir_nota(file):
    path_file = os.path.join(os.path.dirname(os.path.realpath(__file__)),"numeros.txt")

    numbers_list = []

    with open(path_file, mode="r", newline="") as f:
        numbers_list = f.read().splitlines()

    print(numbers_list)

    file_number = ""

    if len(file.split(" ")) > 1:
        file_number = file.split(" ")[1]
        print(file_number)

    if not file_number in numbers_list:
        os.remove(file)
        

if __name__ == "__main__":
    dir = "C:\\Users\\Conape03\\Documents\\Nova pasta"
    os.chdir(dir)

    files = os.listdir(os.getcwd())
    for file in files:
        if file.endswith(".xml"):
            if verificar_tipo_nota(file) == "NFe":
                renomear_nfe(file)
            elif verificar_tipo_nota(file) == "NFSe":
                renomear_nfse(file)
    files = os.listdir(os.getcwd())
    for file in files:
        excluir_nota(file)
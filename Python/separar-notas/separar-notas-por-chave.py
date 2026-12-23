# Script para analisar um diretório com arquivos XML e separá-los conforme certo NCM ou CFOP.

# Importar bibliotecas necessárias
from xml.etree import ElementTree as Xet
import os
import sys
import csv
import tkinter as tk
from tkinter import ttk, filedialog
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(parent_dir)
from utils.converter_nota_pdf import converter_nfe_pdf
from utils.join_pdf import join_pdfs
import shutil
from datetime import datetime

def separar_notas(file):

    tar_dir = "./" + str("NOTAS 5405")

    with open("../chaves.csv", mode='r', newline='', encoding='utf-8') as f:
        next(f)
        reader = csv.reader(f, delimiter=';')
        chaves = [row[0] for row in reader]


    if file.endswith(".xml") and file.replace(".xml", "") in chaves:
        print(True)
        os.makedirs(tar_dir, exist_ok=True)
        shutil.move(file, tar_dir)

if __name__ == "__main__":
    dir = os.path.join(os.path.dirname(__file__), "XMLS")
    os.chdir(dir)
    print(dir)
    files = os.listdir(dir)
    print(len(files))
    for f in files:
        separar_notas(f)
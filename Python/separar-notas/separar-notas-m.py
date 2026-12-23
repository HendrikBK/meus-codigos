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

def analisar_cfop_arquivo(file, *cfop):
    Xet.register_namespace("", "http://www.portalfiscal.inf.br/nfe")
    # Obter a árvore do XML
    tree = Xet.parse(file)
    # Obter a raiz do XML
    root = tree.getroot()
    # Obter os produtos da nota
    itens = root.findall(".//{*}det/{*}prod")

    for item in itens:
        if str(item.find("{*}CFOP").text) in cfop:
            return True

def analisar_ncm_arquivo(file, *ncm):
    Xet.register_namespace("", "http://www.portalfiscal.inf.br/nfe")
    # Obter a árvore do XML
    tree = Xet.parse(file)
    # Obter a raiz do XML
    root = tree.getroot()
    # Obter os produtos da nota
    itens = root.findall(".//{*}det/{*}prod")

    for item in itens:
        if str(item.find("{*}NCM").text) in ncm:
            return True

def listar_notas_desejadas(files, **kwargs):
    options = kwargs

    notas = []

    for f in files:


if __name__ == "__main__":

    def main_script():
        ncm = combo_ncm.get()
        dir = path_entry.get()
        # Destruir a janela da interface
        root.destroy()
        dir = os.path.join(os.path.dirname(__file__), "XMLS")
        os.chdir(dir)
        separar_notas(dir, ncm)
        if str(ncm) in os.listdir(os.getcwd()):
            os.chdir(str(ncm))
            """files = os.listdir(os.getcwd())
            for f in files:
                converter_nfe_pdf(f)
            join_pdfs("Notas -- " + str(ncm))"""

    # Navegar entre diretórios para escolher o desejado
    def browse_path():
        selected_path = filedialog.askdirectory(
            initialdir=r"C:\Users\Conape03\Downloads"
        )
        if selected_path:
            path_variable.set(selected_path)

    os.chdir(os.path.dirname(__file__))

    with open("cfop.csv", mode='r', newline='', encoding='utf-8') as f:
        next(f)
        reader = csv.reader(f, delimiter=';')
        ncms = [row[0] for row in reader]

    # Cria um widget para mostrar o NCM desejado
    root = tk.Tk()
    root.title("CFOP")
    # Permitir o redimensionamento do widget
    root.resizable(True, True)

    # Criar um frame para guardar o navegador de diretórios e o botão
    path_frame = tk.Frame(root)
    path_label = ttk.Label(root, text="Diretório de XMLS")
    path_label.pack(pady=5)
    path_frame.pack(fill=tk.X, padx=10)
    # Criar a variável de diretório e os elementos do widget
    path_variable = tk.StringVar(value=r"C:\Users\Conape03\Downloads")
    path_entry = tk.Entry(path_frame, textvariable=path_variable)
    path_entry.pack(side=tk.LEFT, padx=(0,5), fill='both', expand=True)
    browse_btn = tk.Button(path_frame, text="Navegar", command=browse_path)
    browse_btn.pack(side=tk.RIGHT, padx=(5,0))

    # Criar o widget do NCM
    ncm_label = ttk.Label(root, text="NCM")
    ncm_label.pack(pady=5)
    combo_ncm = ttk.Combobox(root, values=ncms, state="readonly")
    combo_ncm.pack(padx=10)
    combo_ncm.current(0)

    # Criar o botão para obter os dados fornecidos e rodão a função
    btn = tk.Button(root, text="Confirmar", command=main_script)
    btn.pack(padx=10, pady=10)
    # Iniciar o widget
    root.mainloop()
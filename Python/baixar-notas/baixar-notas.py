#  Importar bibliotecas necessárias
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options
import os
import csv
import shutil
import zipfile
import sys
import time
from datetime import datetime
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(parent_dir)
from utils.pad_numero import pad_num
from utils.converter_nota_pdf import converter_nfe_pdf
from utils.join_pdf import join_pdfs
import tkinter as tk
from tkinter import ttk, filedialog

# Verifique se o download acabou
def download_wait(extension):
    time.sleep(3)
    duration = 15
    start_time = time.monotonic()
    file_exists = False
    
    while not file_exists or time.monotonic() - start_time < duration:
        files = os.listdir()
        for file in files:
            if file.endswith(extension):
                file_exists = True

# Baixe as notas de uma empresa e organize os arquivos em um diretório único
def organizar_arquivos(url, nome, mes, ano, driver, **opcoes):
    # Baixe as notas, usando a url construída na main
    baixar_notas(url, driver)
    # Adicione um zero na frente do número do mês, caso seja de um dígito
    mes = pad_num(mes, 2)
    # Crie um diretório para a empresa selecionada
    dest_path = './' + nome + '/' + mes + '.' + ano
    os.makedirs(dest_path, exist_ok=True)
    # Liste os arquivos na pasta downloads
    files = os.listdir()
    # Itere sobre todos os arquivos. Planilhas devem ser renomeadas e movidas, zips de vem ser movidos, descompactados e apagados
    #Erro na Página
    if len(files) > 1:
        for file in files:
            if file.endswith(".xlsx"):
                print("Há arquivo xlsx")
                # Crie um nove nome para a planilha, usando os parêmtros fornecidos
                new_file_name = nome + " " + mes + "." + ano + ".xlsx"
                # Renomeie a planilha
                os.rename(file, new_file_name)
                # Mova a planilha
                shutil.move(new_file_name, dest_path)
            elif file.endswith(".zip"):
                try:
                # Mova o zip
                # shutil.move(file, dest_path)
                # Mude o diretório para a pasta de destino das notas
                #os.chdir(dest_path)
                # Descompacte o zip
                    with zipfile.ZipFile(file, 'r') as zip_ref:
                        zip_ref.extractall()
                    # Apague o zip
                    os.remove(file)
                    # Retorne ao diretório principal
                    #os.chdir('../..')
                except:
                    print("Erro")
        files = os.listdir()
        for file in files:
            if file.endswith(".xml"):
                shutil.move(file, dest_path)
        # Mude o diretório para a pasta de destino das notas
        os.chdir(dest_path)
        # Liste os arquivos na pasta
        xml_files = os.listdir()
        # Itere sobre todos os arquivos
        for xml_file in xml_files:
            # Caso o arquivo seja um xml, converta para pdf e apague o xml
            if xml_file.endswith(".xml"):
                if opcoes["PDFS"]:
                    converter_nfe_pdf(xml_file)
                if not opcoes["XMLS"]:
                    os.remove(xml_file)
        # Crie um pdf com os demais pdfs
        if opcoes["PDFS"] and len(xml_files) > 0:
            join_pdfs(nome + " " + mes + "." + ano)

# Função para baixar notas 
def baixar_notas(url, driver):
    #dataTables_empty
    # Force o navegador a acessar outra página para evitar erros com o SIEG
    driver.get("https://www.google.com")
    # Navegue até a página do SIEG
    driver.get(url)
    WebDriverWait(driver, 300).until(EC.presence_of_element_located((By.ID, "MainContent_cphMainContent_ListXmlFile_ExcelLinkBtn")))
    if len(driver.find_elements(By.CSS_SELECTOR, ".file")) == 0:
        files_exist = False
        print("Não há arquivos")
    else:
        print(len(driver.find_elements(By.CSS_SELECTOR, ".file")))
        files_exist = True
        print("Há arquivos")
    # Tente acessar o site do SIEG
    try:
        if files_exist:
            # Tente localizar o elemento para selecionar todas as notas
            checkbox = WebDriverWait(driver, 300).until(
                EC.presence_of_element_located((By.ID, "lblSelectAll"))
            )
            # Caso o checkbox não esteja selecionado, selecione
            if not checkbox.is_selected():
                checkbox.click()
                # Busque e clique o botão de download de planilha do Excel
            download_btn = WebDriverWait(driver, 300).until(
                EC.element_to_be_clickable((By.ID, "MainContent_cphMainContent_ListXmlFile_ExcelLinkBtn"))
            )
            download_btn.click()
            download_wait(".xlsx")
            # Clique no botão de download para gerar o modal
            driver.find_element(By.CSS_SELECTOR, ".btn.btn-success.float-right.margin-top").click()
            # Procure e clique no botão de download que apareceu no modal, para baixar os xmls
            download_btn = WebDriverWait(driver, 300).until(
                EC.element_to_be_clickable((By.ID, "MainContent_cphMainContent_ListXmlFile_DownloadXml_btnDownloadSelected"))
            )
            download_btn.click()
            download_wait(".zip")
            # Procure e clique no botão de fechar o modal
            #close_btn = download_btn = WebDriverWait(driver, 300).until(
            #    EC.element_to_be_clickable((By.CSS_SELECTOR, ".close"))
            #)
            #close_btn.click()
    # Caso não seja possível abrir o site, retorne um erro
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":

    os.chdir(os.path.dirname(__file__))

    # Ler o arquivo com as empresas
    # Listar as empresas cujas notas devem ser baixadas
    with open("empresas.csv", mode='r', newline='', encoding='utf-8') as f:
        next(f)
        reader = csv.reader(f, delimiter=';')
        empresas = {row[0]: row[1] for row in reader}

    # Definir uma função para obter os dados fornecidos e baixas as notas
    def main_script():
        # Verificar os valores dos checkboxes de casa empresa. Caso seja "False", modificar o dicionário de opções de cada empresa, caso contrário, não fazer nada
        for empresa in empresas_selecionadas:
            key = empresa.get("nome")
            if not botoes_empresas[key].get():
                empresa["baixar_notas"] = False
        # Obter o mês da competência
        mes = combo_meses.get()
        # Obter o ano da competência
        ano = combo_anos.get()
        # Obter o diretório para downloads
        path = path_entry.get()
        # Destruir a janela da interface
        root.destroy()
        # Iniciar o driver
        driver = webdriver.Firefox()
        options = Options()
        options.page_load_strategy = 'eager'
        driver = webdriver.Firefox(options=options)
        driver.set_page_load_timeout(30)
        # Obter um url e rodas a função de organizar arquivos para cada item do dicionário
        for item in empresas_selecionadas:
            nome = item["nome"]
            documento = item["documento"]
            baixar_notas = item["baixar_notas"]
            # Adicionar zeros caso o documento possua menos que 11 (CPF) ou 14 (CNPJ)
            if len(str(documento)) > 11 and len(str(documento)) < 14:
                documento = pad_num(documento, 14)
            elif len(str(documento)) < 11:
                documento = pad_num(documento, 11)
            if baixar_notas:
                # Mudar o diretório para o escolhido
                os.chdir(path)
                # Montar a url de casa empresa
                url = "https://cofre.sieg.com/lista-xml?cnpjdes=" + documento + "&year=" + ano + "&month=" + mes + "&ordertype=4"
                # Executar a função para baixar e organizar arquivos
                organizar_arquivos(url, nome, mes, ano, driver, **opcoes)
            opcoes["XMLS"] = apagar_xmls_var.get()
            opcoes["PDFS"] = apagar_pdfs_var.get()
        
    # Navegar entre diretórios para escolher o desejado
    def browse_path():
        selected_path = filedialog.askdirectory(
            initialdir=r"C:\Users\Conape03\Downloads"
        )
        if selected_path:
            path_variable.set(selected_path)

    # Criar uma lista com 12 meses
    meses = [i for i in range(1,13)]
    # Criar uma lista com anos de 2026 a 2031
    anos = [i for i in range(2020, datetime.now().year + 1)]

    

    # Crie um dicionário para guardar as opções de apagar XMLs ou PDFs
    opcoes = {}

    # Cria um widget para mostrar os campos desejados pelo usuário
    root = tk.Tk()
    root.title("Valores")
    # Permitir o redimensionamento do widget
    root.resizable(True, True)

    # Criar um frame para guardar o navegador de diretórios e o botão
    path_frame = tk.Frame(root)
    path_label = ttk.Label(root, text="Diretório de downloads")
    path_label.pack(pady=5)
    path_frame.pack(fill=tk.X, padx=10)
    # Criar a variável de diretório e os elementos do widget
    path_variable = tk.StringVar(value=r"C:\Users\Conape03\Downloads")
    path_entry = tk.Entry(path_frame, textvariable=path_variable)
    path_entry.pack(side=tk.LEFT, padx=(0,5), fill='both', expand=True)
    browse_btn = tk.Button(path_frame, text="Navegar", command=browse_path)
    browse_btn.pack(side=tk.RIGHT, padx=(5,0))
    # Criar o widget do mês
    meses_label = ttk.Label(root, text="Mês competência")
    meses_label.pack(pady=5)
    combo_meses = ttk.Combobox(root, values=meses, state="readonly")
    if datetime.now().month > 1:
        combo_meses.current(datetime.now().month - 2)
    else:
        combo_meses.current(-1)
    combo_meses.pack(padx=10)
    # Criar o widget do ano
    anos_label = ttk.Label(root, text="Ano")
    anos_label.pack(pady=5)
    combo_anos = ttk.Combobox(root, values=anos, state="readonly")
    anos_length = len(anos)
    if datetime.now().month > 1:
        combo_anos.current(anos_length - 1)
    else:
        combo_anos.current(anos_length - 2)
    combo_anos.pack(padx=10)
    # Crie dois botões para selecionar se deseja-se manter os XMLs e/ou os PDFs
    arquivos_frame = tk.Frame(root)
    apagar_pdfs_var = tk.BooleanVar(value=True)
    apagar_pdfs = tk.Checkbutton(arquivos_frame, text="Manter PDFS", variable=apagar_pdfs_var)
    apagar_xmls_var = tk.BooleanVar(value=False)
    apagar_xmls = tk.Checkbutton(arquivos_frame, text="Manter XMLS", variable=apagar_xmls_var)
    apagar_pdfs.pack(side=tk.LEFT)
    apagar_xmls.pack(side=tk.RIGHT)
    arquivos_frame.pack(fill=tk.X, padx=10)

    
    # Criar checkboxes para item item das empresas
    # Criar um frame para as checkboxes
    empresas_frame = tk.Frame(root)
    # Criar um dicionário vazio para guardar os valores dos checkboxes
    botoes_empresas = {}
    # Criar uma lista vazia para guardar o nome, documento e opção de baixar notas de cada empresa.
    empresas_selecionadas = []
    # Criar um checkbox para item do dicionário
    for key, value in empresas.items():
        botoes_empresas[key] = tk.BooleanVar(value=True)
        cb = tk.Checkbutton(empresas_frame, text=key, variable=botoes_empresas[key])
        cb.pack(anchor='w')
        # Colocar as opções em um dicionário, com o valor de "baixar_notas" como verdadeiro por padrão
        empresa_opcao = {"nome": key, "documento": value, "baixar_notas": True}
        # Colocar o dicionário na lista
        empresas_selecionadas.append(empresa_opcao)
    # Acoplar o frame das checkboxes na tela principal
    empresas_frame.pack(anchor='w')

    # Criar o botão para obter os dados fornecidos e rodão a função
    btn = tk.Button(root, text="Confirmar", command=main_script)
    btn.pack(padx=10, pady=10)
    # Iniciar o widget
    root.mainloop()
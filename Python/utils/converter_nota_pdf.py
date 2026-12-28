# Importar bibliotecas necessárias
from xml.etree import ElementTree as Xet
from brazilfiscalreport.danfe import Danfe
from brazilfiscalreport.danfse import Danfse
import sys
import os
#from utils.limpar_arquivo import limpar_arquivo
parent_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.append(parent_dir)
from limpar_arquivo import limpar_arquivo
import os

def converter_nfe_pdf(xml_file):

    filename = xml_file.replace('xml', 'pdf')

    limpar_arquivo(xml_file)
    with open(xml_file, 'r', encoding='utf-8', errors='replace') as file:
        content = file.read()

    danfe = Danfe(xml=content)
    danfe.output(filename)

def converter_nfse_pdf(xml_file):

    filename = xml_file.replace('xml', 'pdf')

    limpar_arquivo(xml_file)

    with open(xml_file, 'r', encoding='utf-8', errors='replace') as file:
        content = file.read()

    danfe = Danfse(xml=content)
    danfe.output(filename)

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
    elif root.tag == "NFSe" or root.tag == "Nfse" or root.tag == "CompNfse":
        return "NFSe"
    else:
        return "OTHER"

if __name__ == '__main__':
    dir = "C:\\Users\\Conape03\\Downloads"
    os.chdir(dir)
    files = os.listdir(os.getcwd())
    for file in files:
        if file.endswith(".xml"):
            if verificar_tipo_nota(file) == "NFe":
                try:
                    converter_nfe_pdf(file)
                except Exception as e:
                    print(e)
            elif verificar_tipo_nota(file) == "NFSe":
                try:
                    converter_nfse_pdf(file)
                except Exception as e:
                    print(e)
            else:
                print("Other")
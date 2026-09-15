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

if __name__ == '__main__':
    #dir = "C:\\Users\\Conape03\\Downloads"
    dir = "C:\\Users\\Conape03\\Downloads"
    os.chdir(dir)
    files = os.listdir(os.getcwd())
    for file in files:
        if file.endswith(".xml"):
            converter_nfse_pdf(file)
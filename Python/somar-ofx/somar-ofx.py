from ofxparse import OfxParser
import csv
import os
from datetime import datetime

def ofx_to_sheet(file):

  dados = []

  headers = ["DATA", "TIPO", "VALOR"]

  with open(file, encoding="utf-8") as f:
    ofx = OfxParser.parse(f)
    for account in ofx.accounts:
      for tx in account.statement.transactions:
        data = tx.date
        data = data.strftime("%d/%m/%Y")
        lancamento = {"DATA": str(data), "TIPO": str(tx.memo), "VALOR": str(tx.amount)}
        dados.append(lancamento)

  for dict in dados:
    dict["VALOR"] = str(dict["VALOR"]).replace(".", ",").replace("-", "")

  filename = file.replace(".ofx", ".csv")

  with open(filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=headers, delimiter=";")
    writer.writeheader()
    writer.writerows(dados)


def other():
  dados = []

  with open("Extrato_20260106.ofx", encoding="utf-8") as file:
    ofx = OfxParser.parse(file)

    for account in ofx.accounts:
      for tx in account.statement.transactions:
        if len(dados) == 0:
          dict = {"NAME": tx.memo, "TOTAL": tx.amount}
          dados.append(dict)
        else:
          match = next((d for d in dados if d.get("NAME") == tx.memo), None)
          if match == None:
            dict = {"NAME": tx.memo, "TOTAL": tx.amount}
            dados.append(dict)
          else:
            match["TOTAL"] += tx.amount

  headers = ["NAME", "TOTAL"]

  for dict in dados:
    dict["TOTAL"] = str(dict["TOTAL"]).replace(".", ",").replace("-", "")

  with open("totais.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=headers, delimiter=";")
    writer.writeheader()
    writer.writerows(dados)

if __name__ == '__main__':
  dir = os.path.dirname(os.path.realpath(__file__))
  os.chdir(dir)
  files = os.listdir(os.getcwd())
  for file in files:
    if file.endswith(".ofx"):
      ofx_to_sheet(file)
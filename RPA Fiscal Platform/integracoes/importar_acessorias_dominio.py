import os
import shutil
import csv
from datetime import datetime

PASTA_PDFS_RPA = "guias_dominio"
PASTA_DOMINIO_ACESSORIAS = r"C:\Dominio\Importacao\Acessorias"
RELATORIO = "relatorio_importacao_acessorias.csv"

os.makedirs(PASTA_DOMINIO_ACESSORIAS, exist_ok=True)

def importar_pdfs():
    resultados = []
    for arquivo in os.listdir(PASTA_PDFS_RPA):
        if not arquivo.lower().endswith(".pdf"):
            continue
        origem = os.path.join(PASTA_PDFS_RPA, arquivo)
        destino = os.path.join(PASTA_DOMINIO_ACESSORIAS, arquivo)
        shutil.copy2(origem, destino)
        resultados.append({
            "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "arquivo": arquivo,
            "status": "importado"
        })
    with open(RELATORIO, mode="w", newline="", encoding="latin1") as f:
        writer = csv.DictWriter(f, fieldnames=["data","arquivo","status"], delimiter=";")
        writer.writeheader()
        writer.writerows(resultados)
    return resultados
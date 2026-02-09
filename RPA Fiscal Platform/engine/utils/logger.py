import csv
from datetime import datetime
import os

ARQUIVO_LOG = "dados_automacao.csv"
CAMPOS = ["timestamp","portal","razao_social","cnpj","competencia","tipo_guia","status","arquivo_pdf","mensagem"]

def registrar_execucao(portal, razao_social, cnpj, competencia, tipo_guia, status, arquivo_pdf="", mensagem=""):
    existe = os.path.exists(ARQUIVO_LOG)
    with open(ARQUIVO_LOG, mode="a", newline="", encoding="latin1") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS, delimiter=";")
        if not existe:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "portal": portal,
            "razao_social": razao_social,
            "cnpj": cnpj,
            "competencia": competencia,
            "tipo_guia": tipo_guia,
            "status": status,
            "arquivo_pdf": arquivo_pdf,
            "mensagem": mensagem
        })
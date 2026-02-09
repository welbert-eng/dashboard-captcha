from engine.portais.pgfn import executar_pgfn
from engine.portais.receita import executar_receita
from engine.portais.sef_mg import executar_sef_mg
from engine.portais.municipal import executar_municipal
from engine.utils.logger import registrar_execucao
import csv

def processar_dominio(csv_empresas, competencia, portal="TODOS"):
    with open(csv_empresas, newline="", encoding="latin1") as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            cnpj = row.get("CPF/CNPJ") or row.get("CNPJ")
            razao = row.get("Nome/Razão Social") or row.get("RAZAO")
            if portal in ["PGFN", "TODOS"]:
                sucesso, pdf = executar_pgfn(cnpj, competencia)
                registrar_execucao("PGFN", razao, cnpj, competencia, "Parcelamento", "sucesso" if sucesso else "falha", pdf)
            if portal in ["RECEITA", "TODOS"]:
                sucesso, pdf = executar_receita(cnpj, competencia)
                registrar_execucao("Receita", razao, cnpj, competencia, "DARF", "sucesso" if sucesso else "falha", pdf)
            if portal in ["SEF-MG", "TODOS"]:
                sucesso, pdf = executar_sef_mg(cnpj, competencia)
                registrar_execucao("SEF-MG", razao, cnpj, competencia, "ICMS", "sucesso" if sucesso else "falha", pdf)
            if portal in ["MUNICIPAL", "TODOS"]:
                sucesso, pdf = executar_municipal(cnpj, competencia)
                registrar_execucao("Municipal", razao, cnpj, competencia, "ISS", "sucesso" if sucesso else "falha", pdf)
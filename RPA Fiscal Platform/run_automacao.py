from integracoes.client_dominio import processar_dominio
from integracoes.importar_acessorias_dominio import importar_pdfs

CSV_EMPRESAS = "empresas_dominio.csv"
COMPETENCIA = "01/2026"
PORTAL = "TODOS"

def executar():
    print("🚀 Iniciando automação fiscal...")
    processar_dominio(csv_empresas=CSV_EMPRESAS, competencia=COMPETENCIA, portal=PORTAL)
    importar_pdfs()
    print("✅ Automação concluída.")

if __name__ == "__main__":
    executar()
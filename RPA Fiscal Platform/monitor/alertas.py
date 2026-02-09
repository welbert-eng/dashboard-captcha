import smtplib
from email.message import EmailMessage
import sqlite3

DB = "api/data.db"
EMAIL_REMETENTE = "alertas@empresa.com"
EMAIL_SENHA = "SENHA_APP"
EMAIL_DESTINO = ["fiscal@empresa.com"]

def enviar_alerta(mensagem):
    msg = EmailMessage()
    msg["Subject"] = "🚨 Falha RPA Fiscal"
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = ", ".join(EMAIL_DESTINO)
    msg.set_content(mensagem)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_REMETENTE, EMAIL_SENHA)
        smtp.send_message(msg)

def verificar_falhas():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT portal, razao_social, cnpj, competencia, mensagem FROM logs WHERE status='falha' ORDER BY timestamp DESC LIMIT 1")
    falha = c.fetchone()
    conn.close()
    if falha:
        portal, razao, cnpj, comp, msg = falha
        enviar_alerta(f"Portal: {portal}\nEmpresa: {razao}\nCNPJ: {cnpj}\nCompetência: {comp}\nErro: {msg}")

if __name__ == "__main__":
    verificar_falhas()
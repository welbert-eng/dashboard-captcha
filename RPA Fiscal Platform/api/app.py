from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

class Log(BaseModel):
    portal: str
    razao_social: str
    cnpj: str
    competencia: str
    tipo_guia: str
    status: str
    mensagem: str

@app.post("/log")
def registrar(log: Log):
    conn = sqlite3.connect("api/data.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        portal TEXT,
        razao_social TEXT,
        cnpj TEXT,
        competencia TEXT,
        tipo_guia TEXT,
        status TEXT,
        mensagem TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")
    c.execute("""INSERT INTO logs (portal, razao_social, cnpj, competencia, tipo_guia, status, mensagem)
                 VALUES (?, ?, ?, ?, ?, ?, ?)""", 
                 (log.portal, log.razao_social, log.cnpj, log.competencia, log.tipo_guia, log.status, log.mensagem))
    conn.commit()
    conn.close()
    return {"status": "ok"}
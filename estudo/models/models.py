# Importa o db do __init__.py da pasta estudo
from estudo import db

# Importa datetime para gerar a data automática
# Ele pega a data atual e hora atual para salvar no banco de dados 
from datetime import datetime

# Classe de Banco de dados
class Contato(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_envio = db.Column(db.DateTime, default=datetime.now)
    nome = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(100), nullable=True)
    assunto = db.Column(db.String(200), nullable=True)
    mensagem = db.Column(db.String(500), nullable=True)
    respondido = db.Column(db.Integer, default=0)


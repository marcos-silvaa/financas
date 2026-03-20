from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class Usuario(UserMixin,db,Model):
    id= db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(50),unique=True,nullable = False)
    password = db.Column(db.String(50),nullable=False)


class Lancamento(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    tipo = db.Column(db.String(20))
    valor = db.Column(db.Float)
    data = db.Column(db.String(20))
    descricao = db.Column(db.String(200))
    usuario_id = db.Column(db.Integer,db.ForeignKey('usuario.id'))
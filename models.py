from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = 'Usuarios'

    id = db.Column(db.Integer, primary_key=True)
    tipo_documento = db.Column('TipoDocumento', db.String(2), nullable=False)
    numero_documento = db.Column('NumeroDocumento', db.Integer, nullable=False)
    nombres = db.Column('Nombres', db.String(100), nullable=False)
    email = db.Column('Email', db.String(100), unique=True, nullable=False)
    clave = db.Column('Clave', db.Text, nullable=False) 
    created_date = db.Column('CreatedDate', db.DateTime)

class Marcas(db.Model):
    __tablename__ = 'Marcas'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column('Nombre', db.String(50), nullable=False)

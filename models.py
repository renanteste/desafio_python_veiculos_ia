# models.py
from sqlalchemy import (
    Column, Integer, String, Float, create_engine, Index
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    marca = Column(String, index=True, nullable=False)
    modelo = Column(String, index=True, nullable=False)
    ano = Column(Integer, index=True, nullable=False)
    motorizacao = Column(String, nullable=False)
    tipo_combustivel = Column(String, index=True, nullable=False)
    cor = Column(String, nullable=False)
    quilometragem = Column(Integer, nullable=False)
    num_portas = Column(Integer, nullable=False)
    transmissao = Column(String, nullable=False)
    preco = Column(Float, index=True, nullable=False)
    placa = Column(String, unique=True, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "motorizacao": self.motorizacao,
            "tipo_combustivel": self.tipo_combustivel,
            "cor": self.cor,
            "quilometragem": self.quilometragem,
            "num_portas": self.num_portas,
            "transmissao": self.transmissao,
            "preco": self.preco,
            "placa": self.placa,
        }

def get_engine(db_url="sqlite:///vehicles.db"):
    return create_engine(db_url, connect_args={"check_same_thread": False})

def get_session(engine):
    Session = sessionmaker(bind=engine)
    return Session()

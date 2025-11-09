# seed.py
import random
from faker import Faker
from models import Base, Vehicle, get_engine, get_session
from sqlalchemy.orm import sessionmaker

fake = Faker('pt_BR')

MARCAS = ["Volkswagen", "Toyota", "Ford", "Chevrolet", "Honda", "Renault", "Nissan", "Hyundai", "Kia", "Jeep"]
MODELOS = ["Gol","Polo","Corolla","Civic","Onix","Tracker","HB20","Kicks","Tucson","Compass"]
COMBUSTIVEIS = ["gasolina", "flex", "diesel", "eletrico", "hibrido"]
TRANSMISSOES = ["manual", "automatico", "cvt"]
CORES = ["preto", "branco", "prata", "cinza", "azul", "vermelho", "verde"]

def random_engine():
    choices = ["1.0","1.3","1.4","1.6","2.0","2.4","1.5 Turbo","2.0 Turbo","Electric"]
    return random.choice(choices)

def gen_placa():
    # formato brasileiro antigo: XXX1X23 (simplified)
    letters = ''.join(fake.random_uppercase_letter() for _ in range(3))
    numbers = fake.random_number(digits=4)
    return f"{letters}{numbers}"

def seed(n=150, db_url="sqlite:///vehicles.db"):
    engine = get_engine(db_url)
    Base.metadata.create_all(engine)
    session = get_session(engine)

    existing = session.query(Vehicle).count()
    if existing >= n:
        print(f"Já existem {existing} veículos - pulando seed.")
        return

    for _ in range(n):
        marca = random.choice(MARCAS)
        modelo = random.choice(MODELOS)
        ano = random.randint(2005, 2025)
        motorizacao = random_engine()
        tipo_combustivel = random.choice(COMBUSTIVEIS)
        cor = random.choice(CORES)
        quilometragem = random.randint(0, 300_000)
        num_portas = random.choice([2, 3, 4, 5])
        transmissao = random.choice(TRANSMISSOES)
        preco = round(random.uniform(15_000, 350_000), 2)
        placa = gen_placa()
        v = Vehicle(
            marca=marca,
            modelo=modelo,
            ano=ano,
            motorizacao=motorizacao,
            tipo_combustivel=tipo_combustivel,
            cor=cor,
            quilometragem=quilometragem,
            num_portas=num_portas,
            transmissao=transmissao,
            preco=preco,
            placa=placa
        )
        session.add(v)
    session.commit()
    print(f"Seed finalizada: inseridos {n} veículos")

if __name__ == "__main__":
    seed()

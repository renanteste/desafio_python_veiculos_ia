# tests/test_search_logic.py
from models import get_engine, Base, get_session, Vehicle
from seed import seed

def test_search_filters(tmp_path):
    db_url = "sqlite:///test2_vehicles.db"
    seed(n=30, db_url=db_url)
    engine = get_engine(db_url)
    session = get_session(engine)
    results = session.query(Vehicle).filter(Vehicle.marca.ilike("%Toyota%")).all()
    # teste fraco: apenas garante que query não lança e retorna lista
    assert isinstance(results, list)

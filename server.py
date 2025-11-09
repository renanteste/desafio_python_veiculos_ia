# server.py
import socket
import threading
import json
from mcp_protocol import pack_message
from models import get_engine, get_session, Vehicle, Base
from sqlalchemy import and_, or_

HOST = "127.0.0.1"
PORT = 65432

def build_query_filters(filters, session):
    q = session.query(Vehicle)
    conditions = []
    if not filters:
        return q
    if "marca" in filters:
        conditions.append(Vehicle.marca.ilike(f"%{filters['marca']}%"))
    if "modelo" in filters:
        conditions.append(Vehicle.modelo.ilike(f"%{filters['modelo']}%"))
    if "ano_min" in filters:
        conditions.append(Vehicle.ano >= int(filters["ano_min"]))
    if "ano_max" in filters:
        conditions.append(Vehicle.ano <= int(filters["ano_max"]))
    if "tipo_combustivel" in filters:
        conditions.append(Vehicle.tipo_combustivel.ilike(f"%{filters['tipo_combustivel']}%"))
    if "preco_max" in filters:
        conditions.append(Vehicle.preco <= float(filters["preco_max"]))
    if "preco_min" in filters:
        conditions.append(Vehicle.preco >= float(filters["preco_min"]))
    if "quilometragem_max" in filters:
        conditions.append(Vehicle.quilometragem <= int(filters["quilometragem_max"]))
    if conditions:
        q = q.filter(and_(*conditions))
    return q

def handle_client(conn, addr, engine):
    print(f"Conexão de {addr}")
    session = get_session(engine)
    buffer = b""
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break
            buffer += data
            parts = buffer.split(b"\n")
            buffer = parts[-1]
            for raw in parts[:-1]:
                raw = raw.strip()
                if not raw:
                    continue  # evita tentar decodificar vazio
                try:
                    msg = json.loads(raw.decode('utf-8'))
                except Exception as e:
                    # apenas loga o erro localmente, sem tentar responder
                    print(f"[WARN] JSON inválido de {addr}: {e}")
                    continue

                if msg.get("type") == "query":
                    filters = msg.get("filters", {})
                    limit = int(msg.get("limit", 20))
                    q = build_query_filters(filters, session)

                    # ordenação
                    if msg.get("sort") == ["preco_asc"]:
                        q = q.order_by(Vehicle.preco.asc())
                    elif msg.get("sort") == ["preco_desc"]:
                        q = q.order_by(Vehicle.preco.desc())

                    vehicles = q.limit(limit).all()
                    response = {
                        "type": "result",
                        "request_id": msg.get("request_id"),
                        "count": len(vehicles),
                        "vehicles": [v.to_dict() for v in vehicles]
                    }
                    try:
                        conn.sendall(pack_message(response))
                    except Exception as e:
                        print(f"[WARN] Falha ao enviar resposta para {addr}: {e}")
                else:
                    print(f"[WARN] Tipo de mensagem desconhecido: {msg}")
    except Exception as e:
        print(f"[ERRO] Falha na conexão {addr}: {e}")
    finally:
        conn.close()
        session.close()
        print(f"Conexão com {addr} encerrada.")

def run_server(host=HOST, port=PORT, db_url="sqlite:///vehicles.db"):
    engine = get_engine(db_url)
    Base.metadata.create_all(engine)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"MCP Server escutando em {host}:{port}")
        try:
            while True:
                conn, addr = s.accept()
                t = threading.Thread(target=handle_client, args=(conn, addr, engine), daemon=True)
                t.start()
        except KeyboardInterrupt:
            print("Servidor finalizado manualmente.")

if __name__ == "__main__":
    run_server()

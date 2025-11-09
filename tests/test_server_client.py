# tests/test_server_client.py
import threading
import time
import socket
from server import run_server
from seed import seed
from mcp_protocol import pack_message, unpack_message
import json
import uuid

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 65433  # porta de teste

def start_test_server():
    t = threading.Thread(target=run_server, kwargs={"host": SERVER_HOST, "port": SERVER_PORT, "db_url":"sqlite:///test_vehicles.db"}, daemon=True)
    t.start()
    return t

def test_server_client_flow(tmp_path):
    # seed test DB
    seed(n=50, db_url="sqlite:///test_vehicles.db")
    t = start_test_server()
    time.sleep(1)  # aguarda servidor subir
    # envia query simples
    req = {
        "type":"query",
        "request_id": str(uuid.uuid4()),
        "filters": {"marca": "Toyota"},
        "limit": 5
    }
    with socket.create_connection((SERVER_HOST, SERVER_PORT), timeout=5) as s:
        s.sendall(pack_message(req))
        data = s.recv(65536)
        msgs = unpack_message(data)
        assert any(m.get("type")=="result" for m in msgs)

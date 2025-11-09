# mcp_protocol.py
import json

"""
Protocolo MCP simples:
Mensagens JSON com newline delimiting (cada mensagem termina com \n).

Cliente -> Servidor (consulta):
{
  "type": "query",
  "request_id": "uuid-or-int",
  "filters": {
     "marca": "Toyota",
     "ano_min": 2015,
     "ano_max": 2021,
     "tipo_combustivel": "flex",
     "preco_max": 80000
  },
  "limit": 10,
  "sort": ["preco_asc"]  # opcional
}

Servidor -> Cliente (resposta):
{
  "type": "result",
  "request_id": "...",
  "count": 3,
  "vehicles": [ {...}, {...} ]
}

Também suportamos:
{"type":"error","message":"..."}
"""

def pack_message(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode('utf-8')

def unpack_message(raw_bytes):
    """
    Separa possivelmente múltiplas mensagens se vierem juntas.
    Retorna lista de dicts.
    """
    text = raw_bytes.decode('utf-8')
    msgs = []
    for line in text.splitlines():
        if not line.strip():
            continue
        msgs.append(json.loads(line))
    return msgs

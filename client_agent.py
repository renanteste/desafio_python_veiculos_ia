# client_agent.py
import socket
import uuid
import json
import re
from mcp_protocol import pack_message, unpack_message

HOST = "127.0.0.1"
PORT = 65432

def ask(prompt):
    return input(prompt + " ").strip()

# simples NLU heurística para extrair slots
def extract_slots(text):
    slots = {}
    # marca/modelo
    m = re.search(r"\b(marca|marca:)\s*([A-Za-z0-9\-]+)", text, re.I)
    if m:
        slots["marca"] = m.group(2)
    m = re.search(r"\b(modelo|modelo:)\s*([A-Za-z0-9\-]+)", text, re.I)
    if m:
        slots["modelo"] = m.group(2)
    # ano
    m = re.search(r"\b(ano|year)\s*(?:>=|:|=)?\s*(\d{4})", text)
    if m:
        slots["ano_min"] = int(m.group(2))
    m = re.search(r"\b(entre)\s*(\d{4})\s*(e|até|-)\s*(\d{4})", text)
    if m:
        slots["ano_min"] = int(m.group(2))
        slots["ano_max"] = int(m.group(4))
    # combustível
    fuel_types = ["gasolina", "flex", "diesel", "eletrico", "hibrido"]
    for f in fuel_types:
        if re.search(rf"\b{f}\b", text, re.I):
            slots["tipo_combustivel"] = f
            break
    # preço
    m = re.search(r"(\d{1,3}(?:\.\d{3})*(?:,\d{2})?)\s*(?:reais|rs|r\$)?", text)
    if m:
        price_str = m.group(1).replace(".", "").replace(",", ".")
        try:
            slots["preco_max"] = float(price_str)
        except:
            pass

    # ✅ sempre retornar um dicionário, mesmo vazio
    return slots or {}

def interactive_collect():
    print("Olá! Sou o Assistente de Veículos. Diga o que você procura — por exemplo: 'Quero um Corolla 2018 a 2020, flex, até 80.000 reais'.")
    context = {}
    while True:
        text = ask("> ")
        if not text:
            continue
        if text.lower() in ("sair","exit","quit","q"):
            print("Até mais!")
            return None
        slots = extract_slots(text)
        context.update(slots)
        # se já temos marque/modelo/ano ou tipo_combustivel ou preco, vamos perguntar se quer buscar
        important = ["marca","modelo","ano_min","ano_max","tipo_combustivel","preco_max"]
        has_any = any(k in context for k in important)
        if has_any:
            # pergunta aberta: quer filtrar mais?
            follow = ask("Quer adicionar mais filtros (cor, quilometragem máxima, transmissão) ou deseja que eu busque agora? (digite 'buscar')")
            if follow.lower().startswith("buscar") or follow.lower().startswith("ok"):
                return context
            else:
                more_slots = extract_slots(follow)
                context.update(more_slots)
                # loop to allow iterative refinement
                print("Entendido. Quando quiser, diga 'buscar' para enviar a consulta.")
        else:
            # se não entendeu nada, pergunte uma coisa simples
            follow = ask("Não consegui entender bem. Você prefere dizer a marca ou faixa de preço primeiro?")

def send_query_to_server(filters):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        msg = {
            "type": "query",
            "filters": filters,
            "limit": 10,
            "sort": ["preco_asc"],
            "request_id": str(uuid.uuid4())
        }
        payload = json.dumps(msg).encode("utf-8") + b"\n"
        s.sendall(payload)

        buffer = b""
        while True:
            data = s.recv(4096)
            if not data:
                break
            buffer += data
            if b"\n" in buffer:
                break

        try:
            response = json.loads(buffer.decode("utf-8").strip())
        except Exception as e:
            print("[ERRO] Falha ao decodificar resposta:", e)
            return {}
        return response


def pretty_print_results(result):
    count = result.get("count",0)
    vehicles = result.get("vehicles", [])
    if count == 0:
        print("Desculpe — não encontrei veículos compatíveis.")
        return
    print(f"Encontrei {count} veículo(s). Mostrando até {len(vehicles)}:")
    for v in vehicles:
        print(f"- {v['marca']} {v['modelo']} | {v['ano']} | {v['cor']} | {v['quilometragem']} km | R$ {v['preco']:.2f}")

def main():
    while True:
        filters = interactive_collect()
        if filters is None:
            break

        # normaliza preços
        if "preco_max" in filters:
            try:
                filters["preco_max"] = float(filters["preco_max"])
            except:
                filters.pop("preco_max", None)

        print(f"\nEnviando consulta ao servidor com filtros: {filters}\n")
        try:
            result = send_query_to_server(filters)
            pretty_print_results(result)
        except Exception as e:
            print(f"[ERRO] Falha ao contatar servidor: {e}")
if __name__ == "__main__":
    main()

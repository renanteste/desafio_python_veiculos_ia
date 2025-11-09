# 🧠 Desafio Python — Assistente de Veículos

Este projeto implementa um **servidor MCP (Message Communication Protocol)** e um **cliente inteligente** em Python que interagem via **socket TCP**, simulando um assistente capaz de entender consultas em linguagem natural e buscar veículos de acordo com filtros informados (marca, modelo, ano, combustível, preço, etc).

---

## 🚀 Funcionalidades

- Comunicação cliente-servidor via **TCP socket** usando JSON.
- Extração automática de **intenção e filtros** a partir de linguagem natural.
- Filtros por:
  - Marca e modelo
  - Faixa de ano (mínimo e máximo)
  - Tipo de combustível
  - Faixa de preço
  - Quilometragem
- Respostas formatadas com os resultados da busca no banco SQLite.
- Arquitetura modular (server, client, models e protocolo MCP).

---

## 🧩 Estrutura do Projeto

Desafio_python/
├── client_agent.py # Cliente interativo (NLU + envio de filtros)
├── server.py # Servidor TCP que processa consultas
├── models.py # ORM SQLAlchemy com definição do modelo Vehicle
├── mcp_protocol.py # Protocolo simples para empacotar mensagens
├── requirements.txt # Dependências do projeto
└── README.md # Este arquivo

yaml
Copiar código

---

## ⚙️ Como Rodar o Projeto

### 1️⃣ Clone o repositório
```bash
git clone https://github.com/seu-usuario/Desafio_python.git
cd Desafio_python
2️⃣ Crie o ambiente virtual e ative
bash
Copiar código
python -m venv .venv
# Ativar no Windows (PowerShell)
.venv\Scripts\activate
3️⃣ Instale as dependências
bash
Copiar código
pip install -r requirements.txt
4️⃣ Inicie o servidor
bash
Copiar código
python server.py
Saída esperada:

nginx
Copiar código
MCP Server escutando em 127.0.0.1:65432
5️⃣ Em outro terminal, inicie o cliente
bash
Copiar código
python client_agent.py
O assistente iniciará:

css
Copiar código
Olá! Sou o Assistente de Veículos.
Diga o que você procura — por exemplo:
'Quero um Corolla 2018 a 2020, flex, até 80.000 reais'.
💬 Exemplo de Uso
text
Copiar código
> quero um Corolla 2018 a 2020 flex até 90000 reais
Quer adicionar mais filtros (cor, quilometragem máxima, transmissão)
ou deseja que eu busque agora? (digite 'buscar')
> buscar
Encontrei 2 veículos:
- Toyota Corolla | 2019 | Prata | 45.000 km | R$ 85.000,00
- Toyota Corolla | 2018 | Preto | 60.000 km | R$ 80.000,00
🧠 Arquitetura Interna
Componente	Descrição
client_agent.py	Faz o parsing do texto do usuário, extrai filtros e envia via JSON ao servidor
server.py	Recebe mensagens JSON, processa filtros com SQLAlchemy e retorna resultados
models.py	Define o modelo Vehicle e cria o banco SQLite (vehicles.db)
mcp_protocol.py	Define funções pack_message() e unpack_message() para troca de mensagens seguras

🧱 Tecnologias Utilizadas
Python 3.11+

SQLAlchemy — ORM para o banco SQLite

Sockets TCP

Regex / NLU simples para interpretação de linguagem natural

🧑‍💻 Autor
Renan Alves
💼 Projeto: Desafio Python - Assistente de Veículos
📧 Contato: seu.email@exemplo.com

🪪 Licença
Este projeto é distribuído sob a licença MIT.
Sinta-se à vontade para usar, modificar e compartilhar!

⭐ Dica
Se você gostou do projeto, dê uma ⭐ no repositório para apoiar!

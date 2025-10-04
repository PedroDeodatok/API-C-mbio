# Projeto de Câmbio - Banco Central (Boletins Diários) -> MongoDB Atlas

## Como usar

1. Criar ambiente virtual e ativar

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

2. Instalar dependências

```bash
pip install -r requirements.txt
```

3. Criar arquivo `.env` a partir de `.env.example` e preencher `MONGO_URI`.

4. Rodar o script principal

```bash
python index.py
```

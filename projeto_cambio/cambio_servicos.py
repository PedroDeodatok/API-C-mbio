import requests
from cambio_preprocessor import processar_dados

BASE = "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"

def coletar_cambio_dia(moeda: str, data: str):
    endpoint = (
        f"CotacaoMoedaDia(moeda=@moeda,dataCotacao=@dataCotacao)?"
        f"@moeda='{moeda}'&@dataCotacao='{data}'&$top=100&$format=json"
    )
    url = BASE + endpoint
    return _coletar(url)

def coletar_cambio_periodo(moeda: str, data_inicial: str, data_final: str):
    endpoint = (
        f"CotacaoMoedaPeriodo(moeda=@moeda,dataInicial=@dataInicial,"
        f"dataFinalCotacao=@dataFinalCotacao)?"
        f"@moeda='{moeda}'&@dataInicial='{data_inicial}'&@dataFinalCotacao='{data_final}'"
        f"&$top=100&$format=json"
    )
    url = BASE + endpoint
    return _coletar(url)

def _coletar(url: str):
    try:
        resp = requests.get(url, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        print("Erro ao conectar com API de dados abertos:", e)
        return []
    try:
        dados = resp.json()
    except ValueError:
        print("Resposta não é JSON válido.")
        return []
    registros = processar_dados(dados)
    return registros

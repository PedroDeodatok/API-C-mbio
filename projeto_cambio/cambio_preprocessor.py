from models.cambio import Cambio
from datetime import datetime

def _parse_float(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None

def processar_dados(dados_json):
    registros = []
    items = dados_json.get("value", []) if isinstance(dados_json, dict) else []
    for item in items:
        cotacao_compra = _parse_float(item.get("cotacaoCompra"))
        cotacao_venda = _parse_float(item.get("cotacaoVenda"))
        paridade_compra = _parse_float(item.get("paridadeCompra"))
        paridade_venda = _parse_float(item.get("paridadeVenda"))
        data_hora = item.get("dataHoraCotacao")
        try:
            if data_hora:
                dt = datetime.fromisoformat(data_hora)
                data_hora_iso = dt.isoformat()
            else:
                data_hora_iso = None
        except Exception:
            data_hora_iso = data_hora
        cambio = Cambio(
            paridade_compra=paridade_compra,
            paridade_venda=paridade_venda,
            cotacao_compra=cotacao_compra,
            cotacao_venda=cotacao_venda,
            data_hora=data_hora_iso
        )
        registros.append(cambio)
    return registros

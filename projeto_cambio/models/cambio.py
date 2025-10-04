class Cambio:
    def __init__(self, paridade_compra=None, paridade_venda=None, cotacao_compra=None, cotacao_venda=None, data_hora=None):
        self.paridade_compra = paridade_compra
        self.paridade_venda = paridade_venda
        self.cotacao_compra = cotacao_compra
        self.cotacao_venda = cotacao_venda
        self.data_hora = data_hora

    def to_dict(self):
        return {
            "paridade_compra": self.paridade_compra,
            "paridade_venda": self.paridade_venda,
            "cotacao_compra": self.cotacao_compra,
            "cotacao_venda": self.cotacao_venda,
            "data_hora": self.data_hora,
        }

    def __repr__(self):
        return f"Cambio(paridade_compra={self.paridade_compra}, cotacao_compra={self.cotacao_compra}, cotacao_venda={self.cotacao_venda}, data_hora={self.data_hora})"

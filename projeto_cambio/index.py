from cambio_servicos import coletar_cambio_dia, coletar_cambio_periodo
from repositories.cambio_repository import salvar
from config import DB_NAME

def main():
    moeda = "USD"
    modo = input("Digite 'dia' ou 'periodo': ").strip().lower()
    registros = []
    if modo == "dia":
        data = input("Data (DD/MM/AAAA): ")
        registros = coletar_cambio_dia(moeda, data)
    elif modo == "periodo":
        d1 = input("Data inicial (DD/MM/AAAA): ")
        d2 = input("Data final (DD/MM/AAAA): ")
        registros = coletar_cambio_periodo(moeda, d1, d2)
    else:
        print("Modo inválido.")
        return
    if registros:
        quantidade = salvar(registros)
        print(f"{quantidade} registros salvos no banco {DB_NAME}.")
    else:
        print("Nenhum registro para inserir.")

if __name__ == "__main__":
    main()

from database import criar_tabelas, salvar_preco, listar_produtos


def testar_banco():
    print("INICIANDO SISTEMA DE OFERTAS")

    criar_tabelas()

    produtos = [
        {
            "nome": "Smartphone Samsung",
            "loja": "Amazon",
            "link": "https://exemplo.com/samsung",
            "preco": 1299.90
        },
        {
            "nome": "Notebook Lenovo",
            "loja": "Mercado Livre",
            "link": "https://exemplo.com/lenovo",
            "preco": 2499.90
        }
    ]

    for produto in produtos:
        salvar_preco(
            produto["nome"],
            produto["loja"],
            produto["link"],
            produto["preco"]
        )

    print("\nCONSULTANDO BANCO DE DADOS")

    produtos_salvos = listar_produtos()

    for produto in produtos_salvos:
        print(
            f"Produto: {produto['nome']} | "
            f"Loja: {produto['loja']}"
        )

    print("\nTESTE FINALIZADO COM SUCESSO!")


if __name__ == "__main__":
    testar_banco()

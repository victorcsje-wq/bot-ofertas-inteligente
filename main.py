from database import criar_tabelas, salvar_preco, conectar


def testar_banco():

    print("INICIANDO SISTEMA DE OFERTAS")

    # Criar as tabelas
    criar_tabelas()

    # Produtos fictícios para teste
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

    # Registrar preços
    for produto in produtos:

        salvar_preco(
            produto["nome"],
            produto["loja"],
            produto["link"],
            produto["preco"]
        )

    print("\nCONSULTANDO BANCO DE DADOS")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT nome, loja
        FROM produtos
    """)

    resultados = cursor.fetchall()

    for nome, loja in resultados:
        print(f"Produto: {nome} | Loja: {loja}")

    conexao.close()

    print("\nTESTE FINALIZADO COM SUCESSO!")


if __name__ == "__main__":
    testar_banco()

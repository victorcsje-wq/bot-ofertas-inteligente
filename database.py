import sqlite3
from datetime import datetime

BANCO = "ofertas.db"


def conectar():
    return sqlite3.connect(BANCO)


def criar_tabelas():

    conexao = conectar()
    cursor = conexao.cursor()

    # Cadastro dos produtos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            loja TEXT NOT NULL,
            link TEXT NOT NULL,
            criado_em TEXT NOT NULL,
            UNIQUE(loja, link)
        )
    """)

    # Histórico de preços
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historico_precos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id INTEGER NOT NULL,
            preco REAL NOT NULL,
            data_consulta TEXT NOT NULL,

            FOREIGN KEY (produto_id)
            REFERENCES produtos(id)
        )
    """)

    conexao.commit()
    conexao.close()

    print("Banco de dados criado com sucesso!")


def salvar_preco(nome, loja, link, preco):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO produtos
        (nome, loja, link, criado_em)
        VALUES (?, ?, ?, ?)
    """, (
        nome,
        loja,
        link,
        datetime.now().isoformat()
    ))

    cursor.execute("""
        SELECT id FROM produtos
        WHERE loja = ? AND link = ?
    """, (loja, link))

    produto_id = cursor.fetchone()[0]

    cursor.execute("""
        INSERT INTO historico_precos
        (produto_id, preco, data_consulta)
        VALUES (?, ?, ?)
    """, (
        produto_id,
        preco,
        datetime.now().isoformat()
    ))

    conexao.commit()
    conexao.close()

    print(f"Preço registrado: {nome} - R$ {preco:.2f}")


def consultar_historico(produto_id):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT preco, data_consulta
        FROM historico_precos
        WHERE produto_id = ?
        ORDER BY data_consulta DESC
    """, (produto_id,))

    resultados = cursor.fetchall()

    conexao.close()

    return resultados


if __name__ == "__main__":

    criar_tabelas()

    salvar_preco(
        "Smartphone de teste",
        "Loja de teste",
        "https://exemplo.com/produto",
        999.90
    )

    print("Teste concluído!")

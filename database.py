import os
from supabase import create_client

_cliente = None


def conectar():
    global _cliente

    if _cliente is None:
        url = os.environ.get("SUPABASE_URL")
        chave = os.environ.get("SUPABASE_KEY")

        if not url or not chave:
            raise RuntimeError("Credenciais do Supabase não configuradas.")

        _cliente = create_client(url, chave)

    return _cliente


def criar_tabelas():
    conectar()
    print("Conexão com Supabase estabelecida!")


def salvar_preco(nome, loja, link, preco):
    cliente = conectar()

    resposta = cliente.table("produtos").upsert(
        {
            "nome": nome,
            "loja": loja,
            "link": link
        },
        on_conflict="loja,link"
    ).execute()

    produto_id = resposta.data[0]["id"]

    cliente.table("historico_precos").insert(
        {
            "produto_id": produto_id,
            "preco": preco
        }
    ).execute()

    print(f"Preço registrado: {nome} - R$ {preco:.2f}")


def listar_produtos():
    cliente = conectar()

    resposta = cliente.table("produtos").select(
        "nome, loja"
    ).execute()

    return resposta.data

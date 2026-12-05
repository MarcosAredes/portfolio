"""Demonstração pública com dados fictícios, não é o código da GTM."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

COLUNAS = ["pedido", "data", "produto", "quantidade", "preco_unitario"]

def tratar(arquivo):
    df = pd.read_csv(arquivo, dtype="string")
    if list(df.columns) != COLUNAS:
        raise ValueError("Colunas de entrada diferentes do esquema esperado.")
    df = df.apply(lambda col: col.str.strip())
    datas = pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce")
    quant = pd.to_numeric(df["quantidade"], errors="coerce")
    preco = pd.to_numeric(df["preco_unitario"], errors="coerce")
    motivo = pd.Series(pd.NA, index=df.index, dtype="string")
    regras = [
        (df["pedido"].isna() | df["pedido"].eq(""), "pedido ausente"),
        (datas.isna(), "data inválida"),
        (df["produto"].isna() | df["produto"].eq(""), "produto ausente"),
        (~np.isfinite(quant) | quant.le(0) | quant.mod(1).ne(0), "quantidade inválida"),
        (~np.isfinite(preco) | preco.le(0) | ((preco * 100).sub((preco * 100).round()).abs() > 1e-6), "preço inválido"),
    ]
    for invalido, descricao in regras:
        motivo.loc[motivo.isna() & invalido.fillna(True)] = descricao
    duplicadas = df.loc[motivo.isna(), "pedido"].duplicated()
    motivo.loc[duplicadas.index[duplicadas]] = "pedido duplicado"
    validos = df.loc[motivo.isna()].copy()
    validos["data"] = datas.loc[validos.index].dt.strftime("%Y-%m-%d")
    validos["quantidade"] = quant.loc[validos.index].astype("int64")
    validos["preco_centavos"] = (100 * preco.loc[validos.index]).round().astype("int64")
    validos["valor_centavos"] = validos["quantidade"] * validos["preco_centavos"]
    validos = validos.drop(columns="preco_unitario")
    rejeitados = df.loc[motivo.notna()].assign(motivo=motivo.dropna())
    resumo = validos.groupby("produto", as_index=False).agg(
        pedidos=("pedido", "size"), receita_centavos=("valor_centavos", "sum")
    )
    return validos, rejeitados, resumo

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("entrada", type=Path)
    cli.add_argument("saida", type=Path)
    args = cli.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    for nome, dados in zip(("vendas_validas", "rejeicoes", "resumo"), tratar(args.entrada)):
        dados.to_csv(args.saida / f"{nome}.csv", index=False)

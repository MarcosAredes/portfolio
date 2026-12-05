-- Execute com psql a partir da raiz, depois de gerar ./saida/vendas_validas.csv.
BEGIN;
CREATE TEMP TABLE vendas_demo (
    pedido text PRIMARY KEY,
    data date NOT NULL,
    produto text NOT NULL,
    quantidade integer NOT NULL CHECK (quantidade > 0),
    preco_centavos bigint NOT NULL CHECK (preco_centavos > 0),
    valor_centavos bigint NOT NULL CHECK (valor_centavos = quantidade * preco_centavos)
);
\copy vendas_demo FROM 'saida/vendas_validas.csv' WITH (FORMAT csv, HEADER true)
SELECT produto, count(*) AS pedidos, sum(valor_centavos) / 100.0 AS receita_brl
FROM vendas_demo GROUP BY produto ORDER BY receita_brl DESC;
COMMIT;

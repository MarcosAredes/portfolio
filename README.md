# Portfólio MASS

Cópia estática do portfólio de Marcos Aredes, com cases de Dados, BI e Automação.

## Abrir localmente
Na pasta raiz, execute `python -m http.server 8000` e abra http://localhost:8000/.
O serviço de envio do formulário é o mesmo da página anterior; ele não foi acionado durante a revisão.

## O que mudou
- Topo com os cases, currículos PT/EN e atalhos para GitHub e LinkedIn. O formulário para projetos freelancers foi mantido.
- Páginas independentes em `projetos/` para o pipeline, o Radar Econômico e o IDC.
- Demonstração reproduzível de tratamento de vendas em `demo/`, feita do zero com dados fictícios. Não contém arquivos internos nem métricas reais da GTM.
- Previsão de demanda e inspeção visual estão descritas como próximos projetos, sem resultados inventados.
- Os PDFs públicos não incluem telefone, salário ou benefícios. Confira cargo, datas e nível de inglês antes de publicar.

## Executar o exemplo
```
python -m pip install -r demo/requirements.txt
python demo/tratar_vendas.py demo/vendas.csv saida
python -m unittest discover -s demo -v
```

O resultado esperado são 7 vendas válidas, 3 rejeições e R$ 224,50. Para experimentar PostgreSQL, execute `psql -d seu_banco_de_teste -f demo/postgres.sql` a partir da raiz. O script usa uma tabela temporária. Para o Power BI, use a saída `saida/resumo.csv`; nenhum arquivo PBIX está incluído.

## Idiomas
A página inicial mantém português como padrão. Use o seletor **PT / EN** para trocar de idioma na página inicial ou nos três cases. A versão em inglês começa em `/en/` e pode ser compartilhada diretamente quando o site for publicado. As páginas compartilham os mesmos arquivos de currículo e a mesma demo.

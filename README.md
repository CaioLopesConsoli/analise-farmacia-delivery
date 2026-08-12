# Pipeline de Análise de Delivery de Farmácia

Pipeline de análise de dados desenvolvido com Python e Pandas para identificar padrões de pedidos, eficiência de entrega e performance por categoria em uma plataforma de delivery de farmácia.

## Sobre o projeto

Analisa um dataset de 20 pedidos identificando categorias mais lucrativas, clientes de alto valor, pedidos express, eficiência de entrega e impacto de não entregas por categoria.

## Análises realizadas

- Resumo por categoria com total de pedidos, valor médio e avaliação média
- Identificação de pedidos express com alta avaliação
- Cálculo de ticket médio por item
- Classificação de pedidos por porte usando pd.cut
- Identificação de pedidos acima da média por categoria
- Taxa de problema por categoria
- Melhor cliente por categoria
- Score de eficiência de entrega
- Projeção de receita por categoria
- Relatório executivo com principais métricas

## Tecnologias

- Python 3
- Pandas

## Como rodar

```bash
pip install pandas
python pipeline_farmacia.py
```
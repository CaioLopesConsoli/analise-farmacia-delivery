import pandas as pd

pedidos = pd.DataFrame({
    "id_pedido": range(1, 21),
    "cliente": ["Ana", "Bruno", "Carla", "Diego", "Eva", "Felipe", "Gabi", "Hugo", "Iris", "João",
                "Karen", "Lucas", "Maria", "Neto", "Olga", "Paulo", "Rita", "Sérgio", "Tânia", "Ulisses"],
    "categoria": ["Medicamento", "Higiene", "Suplemento", "Medicamento", "Higiene",
                  "Suplemento", "Medicamento", "Higiene", "Suplemento", "Medicamento",
                  "Higiene", "Suplemento", "Medicamento", "Higiene", "Suplemento",
                  "Medicamento", "Higiene", "Suplemento", "Medicamento", "Higiene"],
    "valor": [85.0, 42.0, 120.0, 210.0, 38.0, 95.0, 150.0, 55.0, 180.0, 320.0,
              48.0, 110.0, 175.0, 62.0, 140.0, 280.0, 45.0, 130.0, 195.0, 52.0],
    "itens": [2, 3, 1, 4, 5, 2, 3, 4, 2, 5,
              3, 1, 4, 6, 2, 3, 4, 2, 3, 5],
    "tempo_entrega_min": [35, 22, 45, 28, 18, 52, 40, 25, 48, 30,
                          20, 42, 38, 24, 50, 32, 19, 44, 36, 21],
    "avaliacao": [4.5, 4.8, 4.2, 4.9, 4.7, 3.8, 4.6, 4.9, 4.1, 4.8,
                  4.7, 4.3, 4.6, 4.8, 4.0, 4.9, 4.7, 4.4, 4.5, 4.8],
    "entregue": [True, True, True, True, True, False, True, True, False, True,
                 True, True, False, True, True, True, True, False, True, True]
})

def resumo_categoria(pedidos):

    return pedidos.groupby("categoria").agg({"entregue": 'sum', "valor": 'mean', "tempo_entrega_min": 'mean', "avaliacao": 'mean'})

def pedidos_express(pedidos):

    return pedidos[(pedidos["entregue"] == True) & (pedidos["tempo_entrega_min"] < 25) & (pedidos["avaliacao"] > 4.7)].sort_values("tempo_entrega_min", ascending = True)

def ticket_medio_item(pedidos):

    return pedidos.assign(valor_por_item=lambda x: x["valor"] / x["itens"]).nlargest(5, "valor_por_item")

def classificar_pedido(pedidos):

    return pedidos.assign(porte=lambda x:  pd.cut(
        x["valor"], 
        bins=[-float('inf'), 80, 180, float('inf')], 
        labels=['pequeno', 'medio', 'grande']
    ))

def acima_media_categoria(pedidos):

    return pedidos[pedidos["valor"] > pedidos.groupby("categoria")["valor"].transform("mean")]

def taxa_problema(pedidos):

    return pedidos.assign(negacao=lambda x: ~x["entregue"]).groupby("categoria")["negacao"].mean() * 100

def melhor_cliente_categoria(pedidos):

    return pedidos.loc[pedidos.groupby("categoria")["valor"].idxmax(), ["cliente", "valor"]]

def eficiencia_entrega(pedidos):

    return pedidos.assign(score_de_eficiencia=lambda x: x["avaliacao"] / x["tempo_entrega_min"] * 100).nlargest(5, "score_de_eficiencia")

def projecao_receita(pedidos):

    return pedidos[pedidos["entregue"] == True].groupby("categoria")["valor"].sum().sort_values(ascending = False)

def relatorio_farmacia(pedidos):

    return {"total_pedidos_entregues": pedidos["entregue"].sum(),
            "categoria_maior_receita": pedidos.groupby("categoria")["valor"].sum().idxmax(),
            "cliente_maior_gasto_total": pedidos.groupby("cliente")["valor"].sum().idxmax(),
            "tempo_medio_geral_entrega": pedidos["tempo_entrega_min"].mean(),
            "taxa_geral_entrega": pedidos["entregue"].mean()}
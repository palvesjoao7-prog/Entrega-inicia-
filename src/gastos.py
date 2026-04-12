gastos = []

def adicionar(descricao, valor):
    if valor < 0:
        raise ValueError("Valor não pode ser negativo")
    gastos.append({"descricao": descricao, "valor": valor})

def listar():
    return gastos

def total():
    return sum(g["valor"] for g in gastos)

def remover(indice):
    if indice < 0 or indice >= len(gastos):
        raise IndexError("Índice inválido")
    gastos.pop(indice)
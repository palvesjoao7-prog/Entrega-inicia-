from gastos import adicionar, listar, total, remover

def menu():
    print("\n--- Gerenciador de Gastos ---")
    print("1. Adicionar gasto")
    print("2. Listar gastos")
    print("3. Mostrar total")
    print("4. Remover gasto")
    print("0. Sair")

while True:
    menu()
    op = input("Escolha: ")

    if op == "1":
        desc = input("Descrição: ")
        try:
            valor = float(input("Valor: "))
            adicionar(desc, valor)
            print("Gasto adicionado!")
        except ValueError:
            print("Valor inválido!")

    elif op == "2":
        lista = listar()
        if not lista:
            print("Nenhum gasto cadastrado.")
        for i, g in enumerate(lista):
            print(f"{i} - {g['descricao']} | R$ {g['valor']}")

    elif op == "3":
        print(f"Total gasto: R$ {total()}")

    elif op == "4":
        try:
            i = int(input("Índice do gasto: "))
            remover(i)
            print("Removido!")
        except:
            print("Erro ao remover.")

    elif op == "0":
        break

    else:
        print("Opção inválida!")
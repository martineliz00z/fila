fila = []

atendidos = 0

opcao = 0

while opcao != 5:

    print("1 - Adicionar")
    print("2 - Chamar cliente")
    print("3 - Remover cliente")
    print("4 - Ver fila")
    print("5 - Fechar")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:

        nome = input("Nome do cliente: ")

        if nome in fila:
            print("Esse cliente ja esta na fila")

        else:
            fila.append(nome)

    elif opcao == 2:

        if fila == []:
            print("Fila vazia")

        else:
            print("Chamando", fila[0])

            fila.pop(0)

            atendidos = atendidos + 1

    elif opcao == 3:

        nome = input("Nome para remover: ")

        if nome in fila:
            fila.remove(nome)

        else:
            print("Cliente nao encontrado")

    elif opcao == 4:

        if fila == []:
            print("Nao ha clientes na fila")

        else:

            for nome in fila:
                print(nome)

print("Restaurante fechado")

print("Clientes atendidos:", atendidos)

print("Clientes restantes:")

for nome in fila:
    print(nome)
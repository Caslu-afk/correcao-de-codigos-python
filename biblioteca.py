livros_disponiveis = 10

while True:
    print("\n===== BIBLIOTECA =====")
    print("1 - Emprestar livros")
    print("2 - Devolver livros")
    print("3 - Consultar livros disponíveis")
    print("4 - Encerrar")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        try:
            emprestar_livros = int(input("Quantos livros deseja emprestar? "))
        except ValueError:
            print("Digite apenas numeros!")
            continue

        if emprestar_livros <= 0:
            print("Digite uma quantidade maior que zero!")

        elif emprestar_livros > livros_disponiveis:
            print("Não existem livros suficientes!")

        else:
            livros_disponiveis -= emprestar_livros
            print("Empréstimo realizado!")

    elif opcao == "2":
        try:
            devolucao = int(input("Quantos livros deseja devolver? "))
        except ValueError:
            print("Digite apenas numeros!")
            continue

        if devolucao <= 0:
            print("Devolução precisa ser maior que 0")

        elif devolucao + livros_disponiveis > 10:
            print(
                f"Não é possível devolver essa quantidade! "
                f"A biblioteca comporta no máximo 10 livros e atualmente possui "
                f"{livros_disponiveis} disponíveis."
            )
        else:
            livros_disponiveis += devolucao
            print("Devolução realizada!")

    elif opcao == "3":
        print(f"Livros disponíveis: {livros_disponiveis}")

    elif opcao == "4":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")

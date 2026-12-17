"""
Controle de estoque
Objetivo: desenvolver raciocínio com condições e atualização de variáveis.

"""
# Código com erro

# estoque = 10

# while True:
#     print("\n1 - Vender")
#     print("2 - Consultar estoque")
#     print("3 - Sair")

#     opcao = input("Escolha: ")

#     if opcao == "1":
#         venda = int(input("Quantidade vendida: "))

#         if venda < estoque:
#             estoque = estoque + venda
#             print("Venda realizada!")

#         else:
#             print("Estoque insuficiente!")

#     elif opcao == "2":
#         print(f"Estoque atual: {quantidade}")

#     elif opcao == "3":
#         break


# Código ajeitado

estoque = 10

while True:
    print("\n1 - Vender")
    print("2 - Repor")
    print("3 - Consultar estoque")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        if estoque <= 0:
            print("Não é possível vender! Faça a reposição.")

        else:
            try:
                venda = int(input("Quantidade vendida: "))
            except ValueError:
                print("Digite apenas numeros")
                continue
            if venda <= 0:
                print("Digite uma quantidade maior que 0!")
            elif venda > estoque:
                print("Estoque insuficiente")

            else:
                estoque -= venda
                print("Venda realizada!")

    elif opcao == "2":
        try:
            repor = int(input("Quantidade de reposição: "))
            if estoque + repor > 500:
                print("Limite máximo de estoque atingindo! ")
        except ValueError:
            print("Digite apenas numeros.")
            continue

        if repor <= 0:
            print("Reposição precisa ser maior que 0!")
        else:
            estoque += repor
            print("Reposição concluída!")

    elif opcao == "3":
        print(f"Estoque atual: {estoque}")

    elif opcao == "4":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")

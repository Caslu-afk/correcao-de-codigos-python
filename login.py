"""
Sistema de login
Objetivo: trabalhar com validações e operadores lógicos.

missão:
- Identificar o problema no operador lógico.
- Garantir que usuário e senha sejam validados corretamente.
- Permitir três tentativas de login.
- Encerrar o programa após três erros.

"""

# Código com erro

# usuario_correto = "admin"
# senha_correta = "12345"

# while True:
#     usuario = input("Usuário: ")
#     senha = input("Senha: ")

#     if usuario == usuario_correto or senha == senha_correta:
#         print("Acesso autorizado!")
#         break

#     else:
#         print("Usuário ou senha incorretos!")

# import time

usuario_correto = "admin"
senha_correta = "12345"
tentativas = 0

print("Lembrando que sua senha é composta por numeros, somente!")

while True:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == usuario_correto and senha.isdigit() == senha_correta:
        print(f"Acesso autorizado! Bem-vindo(a): {usuario_correto}")
        break

    else:
        print("Usário ou senha incorretos.")
        tentativas += 1

    if tentativas >= 3:
        print(
            f"Foi atingido o limite máximo de {tentativas} tentativas. Encerrando sistema..."
        )
        break

    #     for segundos in range(60, 0, -1):
    #         print(f"\rTente novamente em {segundos} segundos...", flush=True)
    #         time.sleep(1)
    #         continue

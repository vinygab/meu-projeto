num = int(input("Qual o seu número?"))
print('''Escolha sua base de conversão:
      [1] BINÁRIO
      [2] OCTA
      [3] HEXADECIMAL''')

opcao = int(input("Essa sua opcao:"))

if opcao == 1:
    print(f"{num} na base BINÁRIA é igual a: {bin(num)[2:]}")

elif opcao == 2:
    print(f"{num} na base OCTA é igual a: {oct(num)[2:]}")

elif opcao == 3: 
    print(f"{num} na base HEXADECIMAL é igual a: {hex(num)[2:]}")

else:
    print("Opçao inválida, tente novamente")

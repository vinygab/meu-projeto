
# Lista é uma coleção ordenada e mutável. Permite membros duplicados.
# Index:    0      1    2   3
lista = ["carro", True, 2, 3.5]
print(lista)
print(type(lista))
print("-"*50)

'''lista.append(x)     # adiciona no final
lista.insert(i, x)  # adiciona em posição específica
lista.pop()         # remove o último
lista.pop(i)        # remove índice i
lista.remove(x)     # remove o valor x
lista.sort()        # ordena
lista.reverse()     # inverte
lista.count(x)      # conta ocorrências
len(lista)          # tamanho'''

# Tupla é uma coleção ordenada e imutável. Permite membros duplicados.
# Index:    0      1    2   3
tupla = ("carro", True, 2, 3.5)
print(tupla)
print(type(tupla))
print("-"*50)

# Dicionário é uma coleção ordenada e mutável. Nenhum membro duplicado.
# Usar chave para para encontrar valor, por exemplo: print(dicionario["nome"])
dicionario = {"nome": "carro", "logica": True, "numero": 2, "outroNumero": 3.5}
print(dicionario)
print(type(dicionario))
print("-"*50)

# Conjunto é uma coleção não ordenada e não indexada. Nenhum membro duplicado.
#  Não é indexada, logo não da pra acessar os valores.
conjunto = {"carro", True, 2, 3.5}
print(conjunto)
print(type(conjunto))

# MANIPULAÇÃO DE ARQUIVOS

#open("caminho", "r")

# MODE
# r - leitura
# a - append / incrementar
# w - escrita / pode criar arquivo caso nao tenha
# x - criar arquivo
# r+ - leitura + escrita

#LEITURA

arquivo = open("test.txt", "r")

arquivo.readable() # Retorna true or false se pode ser lido ou nao

print(arquivo.readline()) #Lê a primeira linha do arquivo

lista = (arquivo.readlines()) # Transforma em uma lista

arquivo.close()

#ADICIONAR NO ARQUIVO

arquivo = open ("test.txt", "a") # Adicionar no arquivo
arquivo.write("\noi") # escrever no arquivo


arquivo.close() #fecha o arquivo

arquivo = open("test2.txt", "w") #substitui tudo que esta no arquivo e cria um arquivo novo caso não tenha

arquivo = open("test2.txt", "x") #cria um arquivo

import os #biblioteca para remover arquivo do diretorio
os.remove("test.txt") #remove o arquivo / da erro se ele não existir

#FUNÇÃO -> bloco de código reutilizável

def media(a, b):                  #define a função
    resultado = (a + b) / 2       #calculo da media dos valores a e b
    return resultado              #return para retornar o resultado da media, sem o return imprime NONE

media = media(6, 7)               #os dois valores da media
print(media)

#ESTRUTURA DE REPETIÇÃO
 
#isso é um loop
for n in range(1, 101): #para cada número em um raio de 1 até 100 ele vai exibir o n
   print(n)

soma = 0
for n in range(1, 11):  #loop que vai ser executado 10 vezes adicionand mais 1 até chegar a 10
    soma += 1

print("A soma total é {soma}")

# WHILE - loops até uma determinada causa
# WHILE TRUE - loop infinito
# BREAK - encerra o loop

# loop que se repete até digitar 0
while True:
    pergunta = int(input("Qual é o número: "))
    if pergunta == 0:
        break

print("o programa encerrou!")

#loop que se repete e quando digita 0 soma os outros números
n = 0

while True:
    per = int(input("digite o número: "))
    if per == 0:
        break
    n += per  


print(f"a soma é {n}")


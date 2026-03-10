'''atividades do curso online'''

'''exercicio "is" '''

n = input("digite qualquer coisa: ")
print("o tipo primitivo desse valor é", type(n))
print('so tem espaço?', n.isspace())
print('é um número? ', n.isnumeric())
print('é alfabetico? ', n.isalpha())
print('é alfanumérico? ', n.isalnum())
print('está em maiúsculas? ', n.isupper())
print('está em minúsculas? ', n.islower())
print('está capitalizada? ', n.istitle())

'''exercício .format'''

nome = input('qual é seu nome? ')
print("prazer em te conhecer {:=^20}".format(nome))

'''execício calculadora'''

n1 = int(input("digite um valor: "))
n2 = int(input("digite outro valor: "))

s = n1 + n2
sub = n1 - n2
div = n1 / n2
m = n1 * n2
divi = n1 // n2
pot = n1 ** n2

print("a soma é {}, a subtração é {}, a divisão é {:.3f},".format(s,sub,div), end=' ')
print("a multiplicacão é {}, a divisão inteira é {},".format(m,divi), end=' ')
print("a potencia é {}.".format(pot))

'''exercício sucessor e antecessor do valor'''

n = int(input("digite um numero: "))

suc = n + 1
ant = n - 1

print("O número antecessor é: {}\nO número sucessor é {}". format(ant,suc))

'''exercício dobro,triplo e raiz quadrada de um valor'''

n = float(input("digite um valor: "))

dobro = n * 2
triplo = n * 3
rq = n ** 0.5

print("O dobro de {} é {}\nO triplo de {} é {}\nA raiz quadrada de {} é {}". format(n,dobro,n,triplo,n,rq))

'''exercício média da nota'''

n1 = float(input("Qual sua primeira nota? "))
n2 = float(input("Qual a sua segunda nota? "))

media = (n1 + n2) / 2

print("Sua média é {}". format(media))

'''exercício valor para metros e milimetros'''

n1 = float(input("digite o valor: "))

met = n1*100
mil = n1*1000

print("O valor {} convertido em metros é {}m\nO valor {} convertido em milimetros fica {}mm". format(n1,met,n1,mil))

'''exercício tabuada'''

n1 = int(input("digite um número: "))
tab = n1*1
tab1 = n1*2
tab2 = n1*3
tab3 = n1*4
tab4 = n1*5
tab5 = n1*6
tab6 = n1*7
tab7 = n1*8
tab8 = n1*9
tab9 = n1*10

print('Aqui está a tabuada desse valor:')
print('{} X 1 = {}\n{} X = é {}\n{} X 3 = {}\n{} X 4 = {}\n{} X 5 = {}'. format(n1,tab,n1,tab1,n1,tab2,n1,tab3,n1,tab4))
print('{} X 6 = {}\n{} X 7 = {}\n{} X 8 = {}\n{} X 9 = {}\n{} X 10 = {}'. format(n1,tab5,n1,tab6,n1,tab7,n1,tab8,n1,tab9))

'''exercício R$ - US$'''  '''considerando o valor do dolar (R$5,47)'''

n = float(input("Quanto dinheiro você tem? "))
dolar = 5.47
pd = n / dolar

print("Com R${:.2f} você pode comprar US${:.2f}".format(n,pd))

'''exercício calcular area com altura e largura'''

alt = float(input("Qual a altura da parede em metros? "))
larg = float(input("Qual a largura da parede em metros? "))

calc = larg * alt
tin = calc/2

print("A área da parede é {:.2f}m² e será preciso {:.2f} litros de tinta para pintá-la.". format(calc,tin))

'''exercício desconto'''

preço = float(input("Qual é o preço do produto? "))

desconto = preço * 0.05
pd = preço - desconto

print("Com 5% de deconto você economizou R${:.2f} e o seu produto ficou no valor de R${:.2f}.". format(desconto,pd))

'''exercício aumento salário'''

salario = float(input("Qual o seu salário? "))

calculo = salario * 0.15
aumento = salario + calculo

print("Seu salário de R${:.2f} teve um aumento de 15% e ficou R${:.2f}". format(salario,aumento))

'''exercício conversão de temperatura'''

temp = float(input("Informe a temperatura em °C: "))
calc = temp * 1.8 + 32

print("A temperatura {}°C corresponde a {}°F.". format(temp,calc))

'''exercício aluguel carro'''

dias = float(input("Quantos dias alugados? "))
km = float(input("Quantos Km rodados? "))

calcd = 60 * dias
calck = 0.15 * km
calc = calcd + calck

print("O total a pagar é: R${:.2f}". format(calc))

'''exercício número real'''

n = float(input("digite um número qualquer: "))
print(f"O número {n} tem a parte inteira {n:.0f}")

'''exercício randomizar'''

import random
a = "Vinicius"
b = "Pedro"
c = "Romulo"
d = "Matheus"

r = random.choice([a,b,c,d])
print(f"O aluno que irá apagar o quadro será o {r}")

'''exercício randomizar em ordem'''

import random
a = "Vinicius"
b = "Pedro"
c = "Romulo"
d = "Matheus"

alunos = [a,b,c,d]

r = random.shuffle(alunos)
print(f"O aluno que irá apagar o quadro será o", r) 

'''exercício hipotenusa'''

import math

co = float(input("digite o comprimento do cateto oposto: "))
ca = float(input("digite o comprimento do cateto adjacente: "))
hi = math.hypot (co,ca)

print(f"a hipotenusa vai medir {hi:.2f}")

'''exercicio seno, cosseno e tangente'''

from math import radians, sin, cos, tan 

name = float(input("digite o ângulo que você deseja: "))

seno = sin(radians(name))
print(f"O ângulo de {name} tem o SENO de {seno:.2f}")

tan = tan(radians(name))
print(f"O ângulo de {name} tem o SENO de {tan:.2f}")

cos = cos(radians(name))
print(f"O ângulo de {name} tem o SENO de {cos:.2f}") 

'''exercício ler nome e anaslisar'''

nome = str(input("Qual o seu nome completo? "))
dividido = nome.split()
print(nome.upper())
print(nome.lower())
print(len(nome.replace(" ", "")))
print(len(dividido[0]))

'''exercício digito numero'''

nm = input("digite um número de 0 a 9999:")

print(f"unidade: {nm[0:1]}\ndezena: {nm[1:2]}\ncentena: {nm[2:3]}\nmilhar: {nm[3:4]}")

'''exercício cidade 'santo' '''

nm = str(input("Qual o nome da sua cidade? ")).strip()
print(nm[:5].upper() == 'SANTO')

'''exercício silva'''

nm = str(input("Qual o seu nome? ")).strip()
print(f"Seu nome tem Silva? {'SILVA' in nm.upper()}")

'''exercício analisando str'''

fr = str(input("Digite uma frase: ")).upper().strip()
print(f"A letra 'a' aparece {fr.count('A')} na frase.")
print(f"A letra 'a' apareceu pela primeira vez na posição {fr.find("A")+1}")
print(f"A letra 'a' apareceu pela ultima vez na posição {fr.rfind("A")+1}")

'''exercício analisar nome completo'''

nm = str(input("Qual seu nome completo? ")).strip()
nome = nm.split()
print(f"Muito prazer!\nO seu primeiro nome é {(nome[0])}\nO seu ultimo nome é {nome[len(nome)-1]}")

'''exercício condição''' 

tempo = int(input('Quantos anos tem seu carro?'))
if tempo <=3:
    print('carro novin')
else:
    print('carro capenga')
print('--FIM--')

'''exercicio condicao simplificado'''

n1 = float(input('Digite a primeira nota'))
n2 = float(input('Digite a segunda nota'))
media = (n1 + n2)/2
print(f'a sua media foi {media}')
print('parabens' if media >=6 else 'estude mais')

'''exercicio jogo de adivinhacao'''

from random import randint  #biblioteca de aleatoriedade
from time import sleep      #biblioteca de espera

computador = randint(0,5)   #faz o computador 'pensar'
print('-=-' * 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-' * 20)
jogador = int(input('Em que número pensei?'))
print('PROCESSANDO...')
sleep(3)
if jogador == computador:
    print("VOCE ACERTOU!")
else:
    print(f"VOCE ERROU! Eu pensei no número: {computador}")

'''exercicio radar eletronico'''

vel = float(input('Qual a velocidade atual do carro?'))
if vel > 80:
    print("voce foi multado, dirija mais devagar")
    multa = (vel-80) * 7 
    print(f'voce deve pagar: R${multa}')
else:
    print('tenha um bom dia!')

'''exercicio par ou impar'''

num = int(input('digite um numero qualquer:'))
if num % 2 == 0:
    print("o numero e par")
else:
    print('o numero e impar')

'''exercicio custo de viagem'''

distancia = float(input('Qual a distancia da viagem?'))
print(f'voce esta prestes a fazer uma viagem de {distancia}KM')
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45
print(f'e o preco da sua viagem sera: R${preco}')

'''exercicio ano bissexto'''

from datetime import date   #biblioteca data 

ano = int(input('Qual ano quer analisar?'))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'O ano {ano} e bissexto')
else:
    print(f'O ano {ano} nao e bissexto')

'''exercicio maior e menor valor'''

a = int(input('Primeiro valor:'))
b = int(input('Segundo valor:'))
c = int(input('Terceiro valor:'))
#verificando quem e menor
menor = a
if b<a and b<c:
    menor=b
if c<a and c<b:
    menor = c
#verificando quem e maior
maior = a
if b>a and b>c:
    maior = b
if c>a and c>b:
    maior = c
print(f'o maior valor digitado foi {maior}')
print(f'O menor valor digitado foi {menor}')

'''exercicio aumentos multiplos'''

salario = float(input('Qual o salario do funcionario? R$'))
if salario <= 1250:
    novo = salario + (salario * 15/100)
else:
    novo = salario + (salario * 10/100)
print(f'Quem ganhava R${salario} passa a ganhar {novo} agora')

'''exercicio analisar triangulos'''

print('-=20')
print('Analisador de triangulos')
print('-=20')
r1 = float(input('Primeiro segmento:')) 
r2 = float(input('Segundo segmento:'))
r3 = float(input('Terceiro segmento:'))
if r1<r2 + r3 and r2<r1 + r3 and r3<r1 + r2:
    print('Os segmentos acima podem formar triangulos!')
else:
    print('Os segmentos acima nao podem formar triangulos')

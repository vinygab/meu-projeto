'''exercicio emprestimo bancario'''

vc = float(input('Qual o valor da casa?'))
vs = float(input('Qual o seu salario?'))
qa = int(input('Quantos anos vai pagar?'))
prestacao = vc / (qa * 12)
minimo = vs * 30 / 100
print(f'Para pagar uma casa de R${vc} em {qa} anos'), end=''
print(f'a prestacao sera de R${prestacao}')
if prestacao <= minimo:
    print('emprestimo pode ser concedido')
else:
    print('emprestimo negado')

'''exercicio conversor de bases numericas'''


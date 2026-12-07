print('Digite o seu nome: ')
nome = input()
print('Digite o seu salário: ')
salario = float(input())
print ('Digite o percentual de aumento: ')
percentual = float(input())

aumento = salario * (percentual / 100)
novo_salario = salario + aumento

print('O funcionário {} teve um aumento de R$ {:.2f} e seu novo salário é R$ {:.2f}'.format(nome, aumento, novo_salario))
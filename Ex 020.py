#1.Escreva um programa que leia, nome, idade, sexo e país de orígem.
import pandas as pd

#2. Organize cada leitura como uma lista, e insira em outra lista de armazenamento.

#3. Após isso, crie um data frame usando pandas com suas respectivas colunas.

#4. Calcule usando pandas.
	#4.1 média de idade
	#4.2 moda de idade
	#4.3 mediana da idade

#Base de dados

dados = []

while True:
    nome = input('Digite seu nome: ')
    idade = int(input('Digite sua idade: '))
    sexo = input('Digite seu sexo [M/F]: ').strip().upper()[0]
    pais = input('Digite o país de origem: ')

    pessoa = [nome, idade, sexo, pais]
    dados.append(pessoa)

    continuar = input('Deseja continuar? [S/N]: ').strip().upper()[0]
    if continuar == 'N':
        break

#Retorno dos dados

df = pd.DataFrame(data = dados, columns = ['Nome', 'Idade', 'Sexo', 'País de orígem'])
print(df)
print(f'A média das idades: {df['Idade'].mean()}')
print(f'A moda das idades: {df['Idade'].mode()[0]}')
print(f'A mediana das idades: {df['Idade'].median()}')
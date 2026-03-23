#1.Importe a Base Aula 002 - Exemplo.xlsx
from pickle import FALSE

#2. Encontre a Informação
	#2.1 - Qual país vendeu mais(Total)?
	#2.2 - Qual o melhor vendedor?
	#2.3 - Qual o melhor tipo de loja?
	#2.4 - Qual é o tipo de envio mais usado?
	#2.5 - Qual o público que mais atendemos (Gênero)?
	#2.6 - Quem fez as 3 maiores vendas?
	#2.7 - Adicione uma nova coluna comissão (Total * 5%)

#Base de dados

import pandas as pd

#1.Importe a Base Aula 002 - Exemplo.xlxs
df = pd.read_excel('Base Aula 002 - Exemplo.xlsx')
#print('Colunas da base:', df.columns)
#print('Primeiras linhas')
#print(df.head())
def resposta (coluna, valor):
    resultado = df[[coluna, valor]].groupby([coluna]).sum().reset_index().sort_values(by=valor , ascending=False)
    return resultado
#2.1 - Qual país mais vendeu?
print('-------------------------------------')
print(f'Lista de venda nos países: '
      f'\n{resposta('País', 'Total')}')
print(f'O país que mais vendeu foi: {resposta('País', 'Total').iloc[0,0]}')

#2.2 - Qual o melhor vendedor?
print('-------------------------------------')
print('Lista com os maiores vendedores: '
      f'\n{resposta('Vendedor', 'Total')}'
      f'\nE o melhor vendedor foi: {resposta('Vendedor', 'Total').iloc[0,0]}')

#2.3 - Qual o melhor tipo de loja?
print('-------------------------------------')
print('Lista com as vendas das lojas: ' 
      f'\n{resposta('Loja', 'Total')}'
      f'\nA melhor loja foi: {resposta('Loja', 'Total').iloc[0,0]}')

#2.4 - Qual é o tipo de envio mais usado?
print('-------------------------------------')
print(f'Tipos de envio utilizados: ' 
      f'\n{resposta('Tipo de Envio', 'Peso')}'
      f'\nMais usado é: {resposta('Tipo de Envio', 'Peso').iloc[0,0]}')

#2.5 - Qual o público que mais atendemos (Gênero)?
print('-------------------------------------')
print('A lista de gêneros atendidos:'
      f'\n{resposta('Gênero', 'Quantidade')}'
      f'\nO gênero mais atendido foi: {resposta('Gênero', 'Quantidade').iloc[0,0]}')

#2.6 - Quem fez as 3 maiores vendas?
print('-------------------------------------')
maiores_vendas = df[['Vendedor', 'Total', 'Produto']].groupby(['Vendedor', 'Produto']).sum().reset_index().sort_values(by='Total', ascending=False)
print('Lista maiores vendas'
      f'\n{maiores_vendas}'
      f'\nQuem fez as três maiores vendas foram:'
      f'\n{maiores_vendas.iloc[0,0]}'
      f'\n{maiores_vendas.iloc[1,0]}'
      f'\n{maiores_vendas.iloc[2,0]}')

#2.7 - Adicione uma nova coluna comissão (Total * 5%)
df['Comissão'] = df['Total'] * 0.05
print(df.info())
df.to_excel('Nova Planilha.xlsx')
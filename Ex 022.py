'''
1. Importe a Vendas_Incorreto
2. Trate todos os dados incorretos
3. Analise estatisticamente o arquivo
'''

import pandas as pd

#1. Importe a Vendas_Incorreto
df = pd.read_excel('Vendas_Incorreto.xlsx')

#2. Trate todos os dados incorretos
def limpar_planilha(arquivo):
    #Remove colunas não utiliza
    df.dropna(axis=1,how= 'all', inplace=True)
    #Corrigir colunas númericas  -> preencher valores vazios com 0
    num_colunas =  df.select_dtypes(include=['float64', 'int64']).columns
    df[num_colunas] = df[num_colunas].fillna(0)
    #Corrigir colunas de texto
    objeto_coluna = df.select_dtypes(include=['object']).columns
    df[objeto_coluna] = df[objeto_coluna].fillna('Não informado')
    #Corrigir colunas de datas
    colunas_data = df.select_dtypes(include=['datetime64[ns]']).columns
    df[colunas_data] = df[colunas_data].ffill()
    return df

limpar_planilha('Vendas_Incorreto.xlsx')

print('-------------------------------------------------')
#3. Analise estatisticamente o arquivo
planilha_antiga = pd.read_excel('Vendas_Incorreto.xlsx')

#Quantas colunas estavam sem uso na planilha?
colunas_incompletas = planilha_antiga.columns[planilha_antiga.isna().all()]
colunas_incompletas_1 = len(colunas_incompletas)
print(f'Quantas colunas estavam sem uso na planilha?: {colunas_incompletas_1}')
print('-------------------------------------------------')

#Quantos dados estavam vazios?
dados_vazios = planilha_antiga.isnull().sum()
print(f'Dados vazios não utilizados: {sum(dados_vazios)}')
print('-------------------------------------------------')

#Proporção de células vazias em cada coluna

faltando = planilha_antiga.isna().mean() * 100
print(f'Porcentagem de células vazias em cada coluna'
      f'\n{faltando}')
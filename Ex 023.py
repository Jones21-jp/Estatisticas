#Crie um programa que
'''
1. Importe a biblioteca pandas como pd
2. Leia um DataFrame “Salarios.csv” e nomei-o de df
3. Retorne o head do DataFrame
4. Use o método .info(), para descobrir quantas entradas ele tem
5. Qual é a média de Pagamento Base?
6. Qual é o maior montante pago em OvertimePay?
7. Qual é a profissão do ‘JOSEPH DRISCOLL’
8. Qual o nome da pessoa mais bem paga
9. Qual é a media de pagamento base por ano?
10. Quantas profissoes únicas existem?
'''

#1. Importe a biblioteca pandas como pd
import pandas as pd

#2. Leia um DataFrame “Salarios.csv” e nomei-o de df
df = pd.read_csv('Salaries.csv')
#3. Retorne o head do DataFrame
print(df.head())
#4. Use o método .info(), para descobrir quantas entradas ele tem
print(df.info())
#5. Qual é a média de Pagamento Base?
print(f'A média de Pagamento Base é {df['BasePay'].mean()}')
#6. Qual é o maior montante pago em OvertimePay?
print(f'O maior montante pago é igual a {df['OvertimePay'].max()}')
#7. Qual é a profissão do ‘JOSEPH DRISCOLL’
print(f'A profissão de Joseph Driscoll {df['JobTitle'][df['EmployeeName'] == 'JOSEPH DRISCOLL']}')
#8. Qual o nome da pessoa mais bem paga?
print()
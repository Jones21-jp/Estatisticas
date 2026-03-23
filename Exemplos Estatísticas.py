import statistics
import numpy as np


#6
#Calcule a média aritimética simples, moda, mediana das seguintes notas.

# = 5.7, 6.5, 6.9, 8.3, 8, 4.2, 6.3, 7.4, 6.9

#base de dados
notas = [5.7, 6.5, 6.9, 8.3, 8, 4.2, 6.3, 7.4, 6.9]

def quartis(x):
  print(f'O primeiro quartil é: {np.percentile}')

def analise(x):
    analise(x)
    print(f'media: {statistics.mean:.2f}'
          f'\nmoda: {statistics.mode}'
          f'\nmediana: {statistics.median}')

#Média, moda e mediana
analise(notas)

#7
#Calcule o desvio padrão:

#base de dados
lista = [12, 15, 14, 10, 18, 20, 22, 17, 19, 16]

#Calcular o desvio padrão
desvio_padrao_lista = statistics.stdev(lista)
print(f'Variâncaia: {desvio_padrao_lista:.2f}')

#8
#Calcule a variância

#base de dados
variancia = [5, 7, 8, 6, 9, 10]

#Calculo de variância
variancia_2 = statistics.variance(variancia)
print(f'Variância: {variancia_2}')

#9
#Encontre a mediana:

#base de dados
mediana = [7, 1, 3, 9, 5]

#Encontrando a Mediana
mediana_2 = statistics.median(mediana)
print(f'Mediana: {mediana_2}')

#10
#Calcule o primeiro e o terceiro quartis:

#base de dados
lista_2 = [12, 15, 14, 10, 18, 20, 22, 17, 19, 16, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70]
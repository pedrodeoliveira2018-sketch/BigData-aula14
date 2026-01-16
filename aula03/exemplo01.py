import pandas as pd 

df_planilha_custos = pd.read_csv('./aula03/planilha_de_custos.csv')
# print(df_planilha_custos)

df_planilha_custos['Faturamento Total (R$)'] = (
    df_planilha_custos['Preco de Compra (R$)'] +
    df_planilha_custos['Preco de Compra (R$)'] *
    df_planilha_custos['Imposto (%)'] /100 +
    df_planilha_custos['Frete (R$)'] +
    df_planilha_custos['Taxa Operacional (R$)']





)
print(df_planilha_custos[['Produto','Faturamento Total (R$)']].head())

total_custos = df_planilha_custos['Faturamento Total (R$)'].sum() 
menor_custos = df_planilha_custos['Faturamento Total (R$)'].min() 
media_custos = df_planilha_custos['Faturamento Total (R$)'].mean() 
maior_custos = df_planilha_custos['Faturamento Total (R$)'].max()

print(30*'=')
print('\nResomo: (R$)')
print(f'Total :{total_custos}')
print(f'menor venda :{menor_custos}')
print(f'Media de vendar :{media_custos}')
print(f'Maior venda  :{maior_custos}')


# =======================Medias De Estatisticas - Biblioteca numpy
import numpy as np 

# dados_salario = [2000,2500,3000,3500,4000,30000]

# media = np.mean(dados_salario)
# mediana = np.median(dados_salario)

# print(media)
# print(mediana)


act = np.array(df_planilha_custos['Faturamento Total (R$)'])

media = np.mean(act)
mediana = np.median(act)


#calculando ps quartis

q1 = np.quantile(act,0.25)
q2 = np.quantile(act,0.50)
q3 = np.quantile(act,0.75)

print('\nMedia Estatistica')
print(53*"=")
print(f'media: {media}')
print(f'mediana: {mediana}')
print(q1)
print(q2)
print(q3)

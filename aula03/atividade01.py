import pandas as pd 

df = pd.read_csv('./aula03/planilha_moveis.csv')
print(df)


df  ['Valor Total (R$)'] = (
    df['Vendidos'] *
    df['Preco']
    )

print(df[['Produto','Valor Total (R$)']].head())

total_custos = df['Valor Total (R$)'].sum() 
menor_custos = df['Valor Total (R$)'].min() 
media_custos = df['Valor Total (R$)'].mean() 
maior_custos = df['Valor Total (R$)'].max()

print(30*'=')
print('\nResomo: (R$)')
print(f'Total :{total_custos}')
print(f'menor venda :{menor_custos}')
print(f'Media de vendar :{media_custos}')
print(f'Maior venda  :{maior_custos}')

#=======================Medias De Estatisticas - Biblioteca numpy

act =np.array()
import pandas as pd

df = pd.read_csv("pokemon_data.csv")

##mudança na data

# df['Total'] = df['HP'] + df['Attack'] + df['Defense'] + df['Sp. Atk'] + df['Sp. Def'] + df['Speed'] 

##outra maneira

df['Total'] = df.iloc[:, 4:10].sum(axis=1)

##mudar a ordem

cols = list(df.columns.values)
df = df[cols[0:4] + [cols[-1]] + cols[4:12]]

##exportar data modificada
 
df.to_csv('data_modificada.csv')
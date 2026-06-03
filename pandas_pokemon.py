import pandas as pd

df = pd.read_csv("pokemon.csv")

# ler categorias

print(df.columns)

# ler cada coluna

print(df['Name'])
print(df['Type 1'])
print(df['Type 2'])

# ler varias colunas ao mesmo tempo

print(df[['Name', 'Type 1','Type 2']])

# ler fileira

print(df.iloc[1])

# ler fileiras

print(df.iloc[0:5])

# ler uma localização especifica

print(df.iloc[2,1])

# ler cada pokemon separado

for index, row in df.iterrows():
    print(index, row)

# procurar por um tipo especifico

print(df.loc[df['Type 1'] == "Fire"])
import pandas as pd
import os



todos_os_meses = pd.DataFrame ()


files =[file for file in os.listdir("C:/Users/kikol/Documents/teste/Pandas-Data-Science-Tasks-master/SalesAnalysis/Sales_Data")]  

for file in files:
    df = pd.read_csv(f"C:/Users\kikol/Documents/teste/Pandas-Data-Science-Tasks-master/SalesAnalysis/Sales_Data/{file}")
    todos_os_meses = pd.concat([todos_os_meses, df])


print(todos_os_meses)

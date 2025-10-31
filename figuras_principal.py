import pandas as pd

data_file = pd.read_csv("Figureas.csz")

print("Procesando figuras ...\n")

area = []
perimetro = []

for index, row in data_file.interrows():
	print(f"Fila {index}: FIGURA={row['FIGURA']}), Medida_1={row['MEDIDA_1']}, Medida_2={row['MEDIDA_2']}


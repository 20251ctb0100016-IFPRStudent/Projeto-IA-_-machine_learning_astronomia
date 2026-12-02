import matplotlib.pyplot as plt
import pandas as p

# 1. Lê o dataset e pega uma amostra aleatória de 100 registros (ou use nrows=100 no read_csv para os 100 primeiros)
df = p.read_csv("Estrelas_BuracosNegros_Quasares_DataSetF.csv")
df_amostra = df.dropna(subset=['Temperature (K)', 'Luminosity (L/Lo)']).sample(n=170, random_state=42)

# ---------------------------------------------------------------------- Print de Teste ---------------------------------------------------------------------
print(df_amostra[['Name', 'Spectral Class', 'log_g']].head(10))

# ---------------------------------------------------------------------- Gráfico de Diagrama de Hertzsprung-Russell -----------------------------------------
plt.figure(figsize=(10, 6))

# Passa as colunas direto (sem colchetes em volta!)
x = df_amostra['Temperature (K)']
y = df_amostra['Luminosity (L/Lo)']

# scatter desenha pontos isolados em vez de riscar linhas entre eles
plt.scatter(x, y, color='royalblue', alpha=0.75, edgecolors='black')

# Escala logarítmica para espalhar os dados e eixo X invertido (padrão do Diagrama HR)
plt.xscale('log')
plt.yscale('log')
plt.gca().invert_xaxis()

plt.title("Diagrama de Hertzsprung-Russell (170 registros)")
plt.xlabel("Temperatura em Kelvin (K)")
plt.ylabel("Luminosidade (L/Lo)")
plt.grid(True, which="both", linestyle="--", alpha=0.5)
plt.show()

# --------------------------------------------------------------- Predição ----------------------------------------------------------------------------------

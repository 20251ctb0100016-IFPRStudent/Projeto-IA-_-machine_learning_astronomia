import matplotlib.pyplot as plt
import pandas as p
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

# 1. Lê o dataset e pega uma amostra aleatória de 100 registros (ou use nrows=100 no read_csv para os 100 primeiros)
df = p.read_csv("Estrelas_BuracosNegros_Quasares_DataSetF.csv")
df_amostra = df.dropna(subset=['Temperature (K)', 'Luminosity (L/Lo)']).sample(n=170, random_state=42)

# ---------------------------------------------------------------------- Print de Teste ---------------------------------------------------------------------
print(df_amostra[['Name', 'Spectral Class', 'log_g']].head(10))

# ---------------------------------------------------------------------- Gráfico de Diagrama de Hertzsprung-Russell -----------------------------------------


# Passa as colunas direto (sem colchetes em volta!)


#coloração

plt.style.use('default')
plt.figure(figsize=(10, 6), facecolor='black')

x = df_amostra['Temperature (K)']
y = df_amostra['Luminosity (L/Lo)']

# Intervalos sequenciais sem sobreposição
faixas_espectrais = [
    (30000, 1e7,   "#1900ff"),  # Classe O
    (10000, 30000, "#4a96ff"),  # Classe B
    (7500,  10000, "#6bffc1"),  # Classe A
    (6000,  7500,  "#fff1a4"),  # Classe F
    (5200,  6000,  "#ffe96a"),  # Classe G
    (4200,  5200,  "#fda92b"),  # Classe K (parte 1)
    (3700,  4200,  "#ff7b2b"),  # Classe K (parte 2)
    (2500,  3700,  "#ff4a32"),  # Classe M (parte 1)
    (1,     2500,  "#ff0000"),  # Classe M (parte 2)
]

# Limites verticais (Temperatura das estrelas: 2.000 K a 50.000 K)
plt.axvline(50000, color='black', linestyle='--', linewidth=1.3, alpha=0.8, zorder=3)
plt.axvline(2000,  color='black', linestyle='--', linewidth=1.3, alpha=0.8, zorder=3)

# Limites horizontais (Luminosidade das estrelas: 10^-5 a 10^7 L/Lo)
plt.axhline(1e7,  color='black', linestyle='--', linewidth=1.3, alpha=0.8, zorder=3)
plt.axhline(1e-5, color='black', linestyle='--', linewidth=1.3, alpha=0.8, zorder=3)

# Rótulos das linhas
plt.text(50000, 1e15, ' Limite Temp. (50k K)', fontsize=8.5, fontweight='bold', ha='right', va='top')
plt.text(2000,  1e15, 'Limite Temp. (2k K) ', fontsize=8.5, fontweight='bold', ha='left',  va='top')
plt.text(1e6,   1e7,  ' Limite Lum. Máx (10⁷ L/Lo)', fontsize=8.5, fontweight='bold', ha='left', va='bottom')
plt.text(1e6,   1e-5, ' Limite Lum. Mín (10⁻⁵ L/Lo)', fontsize=8.5, fontweight='bold', ha='left', va='top')

for t_min, t_max, cor in faixas_espectrais:
    plt.axvspan(t_min, t_max, color=cor, alpha=0.45, linewidth=0, zorder=0)

plt.scatter(x, y, color='royalblue', alpha=0.85, edgecolors='black', zorder=2)

plt.xscale('log')
plt.yscale('log')
plt.xlim(1e7, 1)

ax = plt.gca()
ax.tick_params(colors='white', which='both')
for spine in ax.spines.values():
    spine.set_edgecolor('white')

plt.title("Diagrama de Hertzsprung-Russell", color='white')
plt.xlabel("Temperatura superfície em Kelvin (K)", color='white')
plt.ylabel("Luminosidade (L/Lo)", color='white')
plt.grid(True, which="both", linestyle="--", alpha=0.4, zorder=1)
plt.show()

# --------------------------------------------------------------- Predição ----------------------------------------------------------------------------------


# 1. Carrega e limpa os dados do seu CSV
df = p.read_csv("Estrelas_BuracosNegros_Quasares_DataSetF.csv")
features = ['Temperature (K)', 'Luminosity (L/Lo)', 'log_g']
df_limpo = df.dropna(subset=features + ['Spectral Class']).copy()

# Extrai apenas a letra principal da classe espectral (O, B, A, F, G, K, M)
df_limpo['Classe_Principal'] = df_limpo['Spectral Class'].str[0]

X = df_limpo[features]
y = df_limpo['Classe_Principal']

# 2. Define os modelos (com StandardScaler para equilibrar as escalas)
clf1 = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=1))
clf2 = RandomForestClassifier(n_estimators=100, random_state=1)
clf3 = make_pipeline(StandardScaler(), GaussianNB())

eclf = VotingClassifier(
    estimators=[('lr', clf1), ('rf', clf2), ('gnb', clf3)],
    voting='hard'
)

# 3. Avalia a precisão de cada modelo com Validação Cruzada (5 divisões)
for clf, label in zip([clf1, clf2, clf3, eclf], ['Logistic Regression', 'Random Forest', 'Naive Bayes', 'Ensemble (Votação)']):
    scores = cross_val_score(clf, X, y, scoring='accuracy', cv=5)
    print(f"Acurácia: {scores.mean():.2%} (+/- {scores.std():.2%}) [{label}]")

# 4. Treina o modelo final (Ensemble) e testa uma predição real
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
eclf.fit(X_train, y_train)

# Exemplo de predição com uma estrela parecida com o Sol (5778 K, Luminosidade 1.0, log_g 4.44)
nova_estrela = p.DataFrame([[5778.0, 1.0, 4.44]], columns=features)
classe_prevista = eclf.predict(nova_estrela)
print(f"\nClasse espectral prevista para a nova estrela: {classe_prevista[0]}")

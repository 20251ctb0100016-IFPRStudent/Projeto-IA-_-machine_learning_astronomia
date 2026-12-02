import matplotlib.pyplot as plt
import pandas as p
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier, VotingClassifier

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
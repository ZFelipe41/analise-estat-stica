import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 1. Carregar os dados
df = pd.read_csv('ecommerce_estatistica.csv')

# --- LIMPEZA E CONVERSÃO DE DADOS ---
# Garante que as colunas sejam números para evitar erros matemáticos
cols_num = ['Preço', 'Qtd_Vendidos', 'Nota']
for col in cols_num:
    df[col] = pd.to_numeric(df[col], errors='coerce')
df = df.dropna(subset=cols_num)

# 2. Configuração da Figura (Aumentei o tamanho para caber tudo)
plt.figure(figsize=(15, 20))
sns.set_theme(style="whitegrid")

# --- GRÁFICOS ANTERIORES (Mantidos para conferência) ---

# 1. Histograma (Notas)
plt.subplot(4, 2, 1)
sns.histplot(df['Nota'], kde=True, color='skyblue')
plt.title('Distribuição de Notas dos Produtos')
plt.xlabel('Nota')
plt.ylabel('Frequência')

# 2. Dispersão (Preço vs Vendas)
plt.subplot(4, 2, 2)
sns.scatterplot(data=df, x='Preço', y='Qtd_Vendidos', alpha=0.5)
plt.title('Relação: Preço vs Quantidade Vendida')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade Vendida')

# 3. Mapa de Calor (Correlação)
plt.subplot(4, 2, 3)
corr = df.select_dtypes(include=['number']).corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Matriz de Correlação')

# 4. Barra (Vendas por Temporada)
plt.subplot(4, 2, 4)
sns.barplot(data=df, x='Temporada', y='Qtd_Vendidos', estimator=np.mean)
plt.title('Média de Vendas por Temporada')
plt.xlabel('Temporada')
plt.ylabel('Média de Vendas')

# --- 5. GRÁFICO DE PIZZA (CORRIGIDO E LIMPO) ---
ax5 = plt.subplot(4, 2, 5)

# Sugestão da EBAC: Usar ax=ax para evitar conflitos com o Mapa de Calor
# Mas, primeiro, vamos agrupar as categorias pequenas em 'Outros'

# Passo 1: Conta as vendas por gênero
vendas_por_genero = df['Gênero'].value_counts()

# Passo 2: Define quem são os grandes (Top 3: Feminino, Masculino, Sem gênero)
# Se houver outros grandes, eles também entram.
generos_principais = vendas_por_genero.nlargest(3).index

# Passo 3: Cria uma nova coluna limpando os pequenos
df_pizza = df.copy()
df_pizza['Gênero_Limpo'] = df_pizza['Gênero'].apply(lambda x: x if x in generos_principais else 'Outros')

# Passo 4: Gera o gráfico usando a nova coluna limpa
df_pizza['Gênero_Limpo'].value_counts().plot.pie(
    autopct='%1.1f%%', 
    startangle=90, 
    shadow=True, 
    ax=ax5, 
    colors=sns.color_palette('pastel') # Cores mais suaves
)

ax5.set_title('Proporção de Vendas por Gênero')
ax5.set_ylabel('') # Remove o nome da coluna no eixo Y

# --- 6. Gráfico de Regressão (Tendência) ---
plt.subplot(4, 2, 6)
sns.regplot(data=df, x='Preço', y='Qtd_Vendidos', scatter_kws={'alpha':0.2}, line_kws={'color':'red'})
plt.title('Tendência: Preço vs Vendas')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade Vendida')

plt.tight_layout()
plt.show()
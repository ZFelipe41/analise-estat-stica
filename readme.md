# Como Rodar

1. Tenha o arquivo ecommerce_estatistica.csv na pasta.
2. Instale as dependências: pip install pandas matplotlib seaborn numpy.
3. Execute: python index.py.

# Visualizações Geradas

*O script processa a base e gera um dashboard com 6 análises principais:*
Distribuição de Notas: Histograma para medir satisfação.

Preço vs Vendas: Dispersão para entender elasticidade.

Matriz de Correlação: Mapa de calor para identificar variáveis ligadas.

Média por Temporada: Gráfico de barras com média (np.mean).

Vendas por Gênero: Gráfico de pizza otimizado (Feminino, Masculino e Sem Gênero).

Tendência: Regressão linear para previsão de vendas.

## Soluções Técnicas (Data Engineering)
1. Para garantir a precisão dos gráficos, foram aplicadas as seguintes tratativas:
2. Tipagem: Conversão forçada de dados para numérico (pd.to_numeric) para evitar falhas de cálculo.
3. Limpeza: Remoção automática de valores nulos ou inválidos (dropna).
4. Interface: Uso de eixos específicos (ax) e tight_layout para evitar sobreposição visual no dashboard
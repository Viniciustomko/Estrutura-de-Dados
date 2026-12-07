import pandas as pd
import random
import time
import sys
import copy
import matplotlib.pyplot as plt

# Aumenta o limite de recursão do Python para suportar a divisão de 20 mil linhas
sys.setrecursionlimit(30000)

# =====================================================================
# 1. DEFINIÇÃO DO ALGORITMO (Merge Sort)
# =====================================================================
def merge_sort(dados, coluna):
    if len(dados) <= 1:
        return dados.copy()

    meio = len(dados) // 2

    # Passa o índice da coluna adiante nas chamadas recursivas
    esquerda = merge_sort(dados[:meio], coluna)
    direita = merge_sort(dados[meio:], coluna)

    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        # Acessa os elementos usando o índice da coluna
        if esquerda[i][coluna] <= direita[j][coluna]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])

    return resultado

# =====================================================================
# 2. CARREGAMENTO DOS DADOS REAIS DA PLANILHA
# =====================================================================
NOME_ARQUIVO = "baseDadosComFiltro 1.xlsx"
COLUNA_ALVO = "areaMunKm"  # Nome exato da coluna na planilha

print(f"Lendo as 20 mil linhas de '{NOME_ARQUIVO}'...")
try:
    df = pd.read_excel(NOME_ARQUIVO)
except FileNotFoundError:
    print(f"[ERRO] O arquivo '{NOME_ARQUIVO}' não foi encontrado. Coloque-o na mesma pasta do script.")
    sys.exit()

if COLUNA_ALVO not in df.columns:
    raise KeyError(f"A coluna '{COLUNA_ALVO}' não foi encontrada na planilha. As disponíveis são: {list(df.columns)}")

# Descobre o índice numérico da coluna 'areaMunKm'
coluna_idx = df.columns.get_loc(COLUNA_ALVO)
print(f"Ordenação configurada para a coluna: '{COLUNA_ALVO}' (Índice: {coluna_idx})")

# Converte o DataFrame para formato de lista de listas pura para o algoritmo
dados_originais = df.values.tolist()

# =====================================================================
# 3. PREPARAÇÃO DOS CENÁRIOS DE TESTE
# =====================================================================
print("Preparando cenários (Inversamente Ordenada e Aleatória)...")

# Cenário 1: Inversamente ordenado
dados_ordenados_df = df.sort_values(by=COLUNA_ALVO, ascending=False)
dados_inversos = dados_ordenados_df.values.tolist()

# Cenário 2: Completamente aleatório
dados_aleatorios = copy.deepcopy(dados_originais)
random.shuffle(dados_aleatorios)

resultados = []

# =====================================================================
# 4. EXECUÇÃO DOS TESTES DE TEMPO
# =====================================================================
print("\nIniciando testes de ordenação (Merge Sort)...")

# Medição 1: Lista Inversamente Ordenada
print("Executando Simulação 1 (Inversamente Ordenada)...")
inicio = time.perf_counter()
resultado_inverso = merge_sort(dados_inversos, coluna_idx)
fim = time.perf_counter()
tempo_inverso = fim - inicio

# Medição 2: Lista Aleatória
print("Executando Simulação 2 (Aleatória)...")
inicio = time.perf_counter()
resultado_aleatorio = merge_sort(dados_aleatorios, coluna_idx)
fim = time.perf_counter()
tempo_aleatorio = fim - inicio

# =====================================================================
# 5. PROCESSAMENTO E EXIBIÇÃO DOS RESULTADOS TEXTUAIS
# =====================================================================
resultados.append([
    "Merge Sort",
    tempo_inverso,
    tempo_aleatorio
])

diferenca = tempo_inverso - tempo_aleatorio

print("\n" + "="*30)
print("MERGE SORT - RESULTADOS")
print("="*30)
print(f"Simulação 1 - Inversamente ordenada: {tempo_inverso:.2e} segundos ({tempo_inverso:.4f} segundos)")
print(f"Simulação 2 - Aleatória:              {tempo_aleatorio:.2e} segundos ({tempo_aleatorio:.4f} segundos)")
print()
print(f"Diferença entre os tempos: {abs(diferenca):.2e} segundos")
print()

if diferenca > 0:
    print(f"O algoritmo gastou {diferenca:.4f} segundos a mais na situação inversamente ordenada.")
elif diferenca < 0:
    print(f"O algoritmo gastou {abs(diferenca):.4f} segundos a mais na situação aleatória.")
else:
    print("O algoritmo apresentou o mesmo tempo nas duas situações.")

# =====================================================================
# 6. GERAÇÃO DO GRÁFICO DE EXECUÇÃO (Matplotlib)
# =====================================================================
print("\nGerando o gráfico de desempenho...")

# Definição dos cenários e dos tempos medidos
cenarios = ['Inversamente Ordenada', ' Aleatória']
tempos = [tempo_inverso, tempo_aleatorio]
cores_barras = ['#8e44ad', '#27ae60']  # Cores: Roxo e Verde

plt.figure(figsize=(8, 5.5))

# Criando as colunas do gráfico com bordas nítidas
barras = plt.bar(cenarios, tempos, color=cores_barras, width=0.45, edgecolor='black', alpha=0.85)

# Títulos, legendas e estilização dos eixos
plt.title('Análise de Tempo de Execução: Merge Sort (20 mil linhas)', fontsize=13, fontweight='bold', pad=15)
plt.ylabel('Tempo de Execução ', fontsize=11, labelpad=10)
plt.xlabel('Cenários de Teste', fontsize=12, labelpad=10)
plt.grid(axis='y', linestyle=':', alpha=0.6)

# Adicionando o tempo exato com 4 casas decimais acima de cada coluna
for barra in barras:
    altura_barra = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2.0, altura_barra + (altura_barra * 0.005),
             f'{altura_barra:.4f}s',
             ha='center', va='bottom', fontsize=10, fontweight='bold')

# Ajusta as margens da janela para evitar cortes de texto
plt.tight_layout()

# Abre a janela interativa exibindo o gráfico gerado
plt.show()
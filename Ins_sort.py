import pandas as pd
import random
import time
import copy
import matplotlib.pyplot as plt

# =====================================================================
# 1. DEFINIÇÃO DO ALGORITMO (Insertion Sort)
# =====================================================================
def insertion_sort(dados, coluna):
    # Cópia profunda garante isolamento completo dos dados na memória
    dados = copy.deepcopy(dados)
    for i in range(1, len(dados)):
        atual = dados[i]
        j = i - 1
        # Compara com base no índice da coluna informada
        while j >= 0 and dados[j][coluna] > atual[coluna]:
            dados[j + 1] = dados[j]
            j -= 1
        dados[j + 1] = atual
    return dados

# =====================================================================
# 2. CARREGAMENTO DOS DADOS REAIS DA PLANILHA
# =====================================================================
NOME_ARQUIVO = "baseDadosComFiltro 1.xlsx"
COLUNA_ALVO = "areaMunKm"  # Nome exato da coluna na planilha

print(f"Lendo as 20 mil linhas de '{NOME_ARQUIVO}'...")
try:
    df = pd.read_excel(NOME_ARQUIVO)
except FileNotFoundError:
    raise FileNotFoundError(f"Erro: O arquivo '{NOME_ARQUIVO}' não foi encontrado no diretório atual. Verifique o caminho.")

# Validação para garantir que a coluna existe no arquivo
if COLUNA_ALVO not in df.columns:
    raise KeyError(f"A coluna '{COLUNA_ALVO}' não foi encontrada. Colunas disponíveis: {list(df.columns)}")

# Descobre o índice numérico da coluna 'areaMunKm'
coluna_idx = df.columns.get_loc(COLUNA_ALVO)
print(f"Ordenação será feita com base na coluna: '{COLUNA_ALVO}' (Índice: {coluna_idx})")

# Converte o DataFrame para o formato de lista de listas esperado pelo algoritmo
dados_originais = df.values.tolist()

# =====================================================================
# 3. PREPARAÇÃO DOS CENÁRIOS DE TESTE
# =====================================================================
print("Preparando cenários (Inversamente Ordenada e Aleatória)...")

# Cenário 1: Inversamente ordenado com base na coluna escolhida
dados_ordenados_df = df.sort_values(by=COLUNA_ALVO, ascending=False)
dados_inversos = dados_ordenados_df.values.tolist()

# Cenário 2: Totalmente aleatório
dados_aleatorios = copy.deepcopy(dados_originais)
random.shuffle(dados_aleatorios)

resultados = []

# =====================================================================
# 4. EXECUÇÃO DOS TESTES DE TEMPO
# =====================================================================
# Nota: 20k linhas em Insertion Sort vai demorar alguns minutos no Pior Caso
print("\nIniciando testes de ordenação (Insertion Sort)...")

# Medição 1: Lista Inversamente Ordenada (Pior Caso)
print("Executando Simulação 1 (Inversamente Ordenada)... ", end="", flush=True)
inicio = time.perf_counter()
resultado_inverso = insertion_sort(dados_inversos, coluna_idx)
fim = time.perf_counter()
tempo_inverso = fim - inicio
print(f"Concluído em {tempo_inverso:.2f} segundos.")

# Medição 2: Lista Aleatória (Caso Médio)
print("Executando Simulação 2 (Aleatória)... ", end="", flush=True)
inicio = time.perf_counter()
resultado_aleatorio = insertion_sort(dados_aleatorios, coluna_idx)
fim = time.perf_counter()
tempo_aleatorio = fim - inicio
print(f"Concluído em {tempo_aleatorio:.2f} segundos.")

# =====================================================================
# 5. PROCESSAMENTO E EXIBIÇÃO DOS RESULTADOS TEXTUAIS
# =====================================================================
resultados.append([
    "Insertion Sort",
    tempo_inverso,
    tempo_aleatorio
])

diferenca = tempo_inverso - tempo_aleatorio

print("\n" + "="*30)
print("INSERTION SORT - RESULTADOS")
print("="*30)
print(f"Simulação 1 - Inversamente ordenada: {tempo_inverso:.2e} segundos ({tempo_inverso:.2f} segundos)")
print(f"Simulação 2 - Aleatória:              {tempo_aleatorio:.2e} segundos ({tempo_aleatorio:.2f} segundos)")
print()
print(f"Diferença entre os tempos: {abs(diferenca):.2e} segundos")
print()

if diferenca > 0:
    print(
        f"O algoritmo gastou {diferenca:.2f} segundos a mais "
        f"na situação inversamente ordenada."
    )
elif diferenca < 0:
    print(
        f"O algoritmo gastou {abs(diferenca):.2f} segundos a mais "
        f"na situação aleatória."
    )
else:
    print("O algoritmo apresentou o mesmo tempo nas duas situações.")

# =====================================================================
# 6. PLOTAGEM DO GRÁFICO COMPARATIVO (Matplotlib)
# =====================================================================
print("\n Gerando o gráfico de desempenho...")

# Configuração das séries e rótulos do gráfico
cenarios = ['Inversamente Ordenada', 'Aleatória']
tempos = [tempo_inverso, tempo_aleatorio]
cores_barras = ['#8e44ad', '#27ae60']   # cor

plt.figure(figsize=(8, 5.5))

# Desenha as colunas
barras = plt.bar(cenarios, tempos, color=cores_barras, width=0.45, edgecolor='black', alpha=0.85)

# Títulos e formatações estéticas dos eixos
plt.title('Análise de Tempo de Execução: Insertion Sort (20 mil linhas)', fontsize=13, fontweight='bold', pad=15)
plt.ylabel('Tempo de Execução ', fontsize=11, labelpad=10)
plt.xlabel('Cenários de Teste', fontsize=12, labelpad=10)
plt.grid(axis='y', linestyle=':', alpha=0.6)

# Insere os rótulos numéricos com o tempo exato acima de cada coluna
for barra in barras:
    altura_barra = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2.0, altura_barra + (altura_barra * 0.01),
             f'{altura_barra:.2f}s',
             ha='center', va='bottom', fontsize=10, fontweight='bold')

# Ajusta as margens para não cortar textos
plt.tight_layout()

# Abre a tela com o gráfico interativo
plt.show()

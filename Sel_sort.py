import pandas as pd
import random
import time
import matplotlib.pyplot as plt


def selection_sort(dados, coluna):
    dados = dados.copy()
    for i in range(len(dados) - 1):
        menor = i
        for j in range(i + 1, len(dados)):
            if dados[j][coluna] < dados[menor][coluna]:
                menor = j
        dados[i], dados[menor] = dados[menor], dados[i]
    return dados

#  Carregamento dos dados reais da planilha
NOME_ARQUIVO = "baseDadosComFiltro 1.xlsx"
COLUNA_ALVO = "areaMunKm"  # CORRIGIDO: Agora com as maiúsculas corretas

print(f"Lendo as 20 mil linhas de '{NOME_ARQUIVO}'...")
df = pd.read_excel(NOME_ARQUIVO)

# Validação para garantir que a coluna existe no arquivo
if COLUNA_ALVO not in df.columns:
    raise KeyError(f"A coluna '{COLUNA_ALVO}' não foi encontrada na planilha. As colunas disponíveis são: {list(df.columns)}")

# Descobre o índice numérico da coluna 'areaMunKm'
coluna_idx = df.columns.get_loc(COLUNA_ALVO)
print(f"Ordenação será feita com base na coluna: '{COLUNA_ALVO}' (Índice: {coluna_idx})")

# Converte o DataFrame para o formato de lista de listas esperado pelo seu algoritmo
dados_originais = df.values.tolist()

# Preparação dos cenários de teste (20 mil linhas cada)
print("Preparando cenários (Inverso e Aleatória)...")

# Cenário 1: Inversamente ordenado com base na coluna escolhida
dados_ordenados_df = df.sort_values(by=COLUNA_ALVO, ascending=False)
dados_inversos = dados_ordenados_df.values.tolist()

# Cenário 2: Totalmente aleatório
dados_aleatorios = dados_originais.copy()
random.shuffle(dados_aleatorios)

resultados = []

# Execução dos testes de tempo (Atenção: 20k linhas em O(n²) vai demorar)
print("\nIniciando testes de ordenação (isso vai levar alguns minutos devido aos 20 mil registros)...")

# Medição 1: Lista Inversamente Ordenada
print("Executando Simulação 1 (Inversa)...")
inicio = time.perf_counter()
resultado_inverso = selection_sort(dados_inversos, coluna_idx)
fim = time.perf_counter()
tempo_inverso = fim - inicio

# Medição 2: Lista Aleatória
print("Executando Simulação 2 (Aleatória)...")
inicio = time.perf_counter()
resultado_aleatorio = selection_sort(dados_aleatorios, coluna_idx)
fim = time.perf_counter()
tempo_aleatorio = fim - inicio

#  Processamento e exibição dos resultados
resultados.append([
    "Selection Sort",
    tempo_inverso,
    tempo_aleatorio
])

diferenca = tempo_inverso - tempo_aleatorio

# --- GERAÇÃO DO GRÁFICO ---
print("\nGerando gráfico de desempenho...")

# Configuração dos dados do gráfico
cenarios = ['Inversamente Ordenado', 'Aleatória']
tempos = [tempo_inverso, tempo_aleatorio]
cores = ['#8e44ad', '#27ae60']   

plt.figure(figsize=(8, 5))

# Criação das barras
barras = plt.bar(cenarios, tempos, color=cores, width=0.5)

# Configurações de títulos e rótulos
plt.title('Comparação de Tempo de Execução - Selection Sort (20 mil linhas)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Cenários de Teste', fontsize=12, labelpad=10)
plt.ylabel('Tempo de Execução ', fontsize=12, labelpad=10)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Adiciona o valor exato do tempo acima de cada barra para facilitar a leitura
for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2.0, altura + (altura * 0.01),
             f'{altura:.2f}s',
             ha='center', va='bottom', fontsize=11, fontweight='bold')

# Ajusta o espaçamento para não cortar textos e exibe o gráfico
plt.tight_layout()
plt.show()



print("\n" + "="*30)
print("SELECTION SORT - RESULTADOS")
print("="*30)
print(f"Simulação 1 - Inversamente ordenada: {tempo_inverso:.2e} segundos ({tempo_inverso:.2f} segundos)")
print(f"Simulação 2 - Aleatória:              {tempo_aleatorio:.2e} segundos ({tempo_aleatorio:.2f} segundos)")
print(f"Diferença entre os tempos:            {abs(diferenca):.2e} segundos\n")

if diferenca > 0:
    print(f"O algoritmo gastou {diferenca:.2f} segundos a mais na situação inversamente ordenada.")
elif diferenca < 0:
    print(f"O algoritmo gastou {abs(diferenca):.2f} segundos a mais na situação aleatória.")
else:
    print("O algoritmo apresentou o mesmo tempo nas duas situações.")

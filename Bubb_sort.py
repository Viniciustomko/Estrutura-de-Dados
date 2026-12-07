import random
import time
import pandas as pd
import matplotlib.pyplot as plt  # Biblioteca do gráfico


#  CARREGAMENTO E CONFIGURAÇÃO DOS DADOS DA PLANILHA
print("Carregando o arquivo 'baseDadosComFiltro 1.xlsx'...")
try:
    df = pd.read_excel("baseDadosComFiltro 1.xlsx")

    # Filtra nulos e converte a coluna desejada para lista
    valores_originais = df["areaMunKm"].dropna().astype(float).tolist()

    # Limita o teste às primeiras 20.000 linhas conforme solicitado
    valores_originais = valores_originais[:20000]

except FileNotFoundError:
    print(
        "Erro: O arquivo 'baseDadosComFiltro 1.xlsx' não foi encontrado."
        "\nCertifique-se de salvar este script na mesma pasta onde está o seu arquivo Excel."
    )
    exit()

total_linhas = len(valores_originais)
print(f"Sucesso! {total_linhas} linhas carregadas para o teste.")

# Criando o pior cenário (Inversamente ordenado) baseado nos seus dados reais
valores_inversos = sorted(valores_originais, reverse=True)


# ==============================================================================
# 2. IMPLEMENTAÇÃO DO ALGORITMO BUBBLE SORT
# ==============================================================================
def bubble_sort(lista_dados):
    dados_copia = lista_dados.copy()
    n = len(dados_copia)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if dados_copia[j] > dados_copia[j + 1]:
                dados_copia[j], dados_copia[j + 1] = (
                    dados_copia[j + 1],
                    dados_copia[j],
                )
    return dados_copia


# ==============================================================================
# 3. EXECUÇÃO E MEDIÇÃO DOS TEMPOS DE CORRIDA
# ==============================================================================

# Medição do tempo - Pior Cenário (Inversamente ordenada)
print(f"\n1. Executando Bubble Sort na lista INVERSAMENTE ORDENADA ({total_linhas} elementos)...")
print("Isso vai demorar alguns minutos. Por favor, aguarde...")
inicio = time.perf_counter()
resultado_inverso = bubble_sort(valores_inversos)
fim = time.perf_counter()
tempo_inverso = fim - inicio
print(f"-> Concluído em {tempo_inverso:.2f} segundos.")

# Medição do tempo - Cenário Real da Planilha (Bagunçado)
print(f"\n2. Executando Bubble Sort na lista ORIGINAL DA PLANILHA ({total_linhas} elementos)...")
print("Isso também vai demorar alguns minutos...")
inicio = time.perf_counter()
resultado_original = bubble_sort(valores_originais)
fim = time.perf_counter()
tempo_aleatorio = fim - inicio
print(f"-> Concluído em {tempo_aleatorio:.2f} segundos.")


# ==============================================================================
# 4. EXIBIÇÃO DO SEU RELATÓRIO COMPARATIVO NO TERMINAL
# ==============================================================================
resultados = [
    ["Algoritmo", "Inversamente ordenada", "Aleatória"],
    ["Bubble Sort", tempo_inverso, tempo_aleatorio],
]

diferenca = tempo_inverso - tempo_aleatorio

print("\n" + "=" * 50)
print("               RESULTADO DO BENCHMARK")
print("=" * 50)
print(f"Simulação 1 - Inversamente ordenada: {tempo_inverso:.2f} segundos")
print(f"Simulação 2 - Aleatória:   {tempo_aleatorio:.2f} segundos")
print("-" * 50)
print(f"Diferença entre os tempos:           {abs(diferenca):.2f} segundos")

if diferenca > 0:
    print(f"O algoritmo gastou {diferenca:.2f} segundos a mais na situação inversamente ordenada.")
elif diferenca < 0:
    print(f"O algoritmo gastou {abs(diferenca):.2f} segundos a mais na situação da planilha original.")
else:
    print("O algoritmo apresentou o mesmo tempo nas duas situações.")


# ==============================================================================
# 5. GERAÇÃO AUTOMÁTICA DO GRÁFICO (EXECUTA APÓS O RUN)
# ==============================================================================
print("\n Gerando o gráfico de desempenho...")

# Define os rótulos do eixo X e os valores coletados do eixo Y
cenarios = ['Inversamente Ordenada', 'Aleatória']
tempos_coletados = [tempo_inverso, tempo_aleatorio]
paleta_cores = ['#8e44ad', '#27ae60']   # cor

# Configura o tamanho da janela do gráfico
plt.figure(figsize=(8, 6))
barras = plt.bar(cenarios, tempos_coletados, color=paleta_cores, width=0.4, align='center')

plt.gca().set_anchor('C')

# Adiciona títulos informativos ao gráfico 
plt.title('Comparação de Tempo - Bubble Sort (20 mil linhas)', fontsize=14, fontweight='bold', pad=15, loc='center')
plt.ylabel('Tempo de Execução', fontsize=12)
plt.xlabel('Cenários de Teste', fontsize=12, labelpad=10)
plt.grid(axis='y', linestyle='--', alpha=0.5)  # Linhas de grade horizontais discretas

# Laço para escrever os segundos exatos acima de cada barra correspondente
for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2.0, altura, f'{altura:.2f} s', 
             ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()

# Salva uma cópia da imagem automaticamente na pasta do projeto
plt.savefig('grafico_bubble_sort.png', dpi=300)
print("[+] Arquivo de imagem 'grafico_bubble_sort.png' salvo automaticamente!")

# ESSA LINHA FAZ O GRÁFICO PULAR NA TELA AUTOMATICAMENTE APÓS A CORRIDA
plt.show()

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.ticker import FuncFormatter, AutoMinorLocator
import copy


#  ACÚMULO DOS RESULTADOS EXECUTADOS

# NOTA: Mantido fixo para alimentar a tabela sem risco de variáveis vazias.
resultados = [
    ["Algoritmo", "Inversamente ordenada", "Aleatória"],
    ["Bubble Sort", 420.52, 210.15],
    ["Selection Sort", 310.24, 308.95],
    ["Insertion Sort", 380.12, 190.45],
    ["Merge Sort", 0.0452, 0.0412],
    ["Quick Sort", 0.0215, 0.0185]
]

# =====================================================================
# 2. CONVERSÃO E ESTRUTURAÇÃO DA MATRIZ DE DADOS
# =====================================================================
tabela_resultados = pd.DataFrame(
    resultados[1:],
    columns=resultados[0]
)

algoritmos = tabela_resultados["Algoritmo"].tolist()
x = np.arange(len(algoritmos))

cores_base = [
    "#1565C0", "#EF6C00", "#2E7D32", "#C62828", "#6A1B9A",
    "#00838F", "#AD1457", "#6D4C41", "#283593", "#558B2F"
]

marcadores_base = ["o", "s", "^", "D", "P", "X", "*", "v", "<", ">"]

cores = [cores_base[i % len(cores_base)] for i in range(len(algoritmos))]
marcadores = [marcadores_base[i % len(marcadores_base)] for i in range(len(algoritmos))]

# =====================================================================
# 3. FUNÇÃO DE RENDERIZAÇÃO GRÁFICA EM POSIÇÃO FIXA CENTRALIZADA
# =====================================================================
def criar_grafico(coluna_tempo, titulo_situacao):
    tempos = tabela_resultados[coluna_tempo].tolist()

    # Define o tamanho compacto fixo e ativa o motor constrained para travar posições
    fig, ax = plt.subplots(figsize=(11, 5), layout="constrained")

    # Linha conectora de fundo
    ax.plot(
        x, tempos,
        color="#263238", linewidth=2.5, linestyle="-", alpha=0.9, zorder=2
    )

    for i, (algoritmo, tempo) in enumerate(zip(algoritmos, tempos)):
        ax.scatter(
            i, tempo,
            s=120, color=cores[i], marker=marcadores[i],
            edgecolor="white", linewidth=1.8, zorder=5, label=algoritmo
        )

        ax.annotate(
            f"{tempo:.2e} s",
            (i, tempo),
            xytext=(0, 14), textcoords="offset points",
            ha="center", va="bottom", fontsize=9, fontweight="bold",
            color=cores[i],
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white", edgecolor=cores[i], linewidth=1.2
            )
        )

    # Configurações do eixo X
    ax.set_xticks(x)
    ax.set_xticklabels(algoritmos, fontsize=10, fontweight="bold")

    # Alinhamento e espaçamento do título principal e subtítulo
    ax.set_title("Comparação do Tempo de Execução dos Algoritmos", fontsize=16, fontweight="bold", pad=30, loc="center")
    ax.text(0.5, 1.04, titulo_situacao, transform=ax.transAxes, ha="center", fontsize=11, color="#555555")

    ax.set_xlabel("Algoritmo de ordenação", fontsize=11, fontweight="bold", labelpad=10)
    ax.set_ylabel("Tempo de execução (segundos)", fontsize=11, fontweight="bold", labelpad=10)

    ax.yaxis.set_major_formatter(FuncFormatter(lambda valor, pos: f"{valor:.1e}"))
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))

    # Grades de fundo lineares e pontilhadas
    ax.grid(which="major", axis="both", linestyle="-", linewidth=0.8, alpha=0.30)
    ax.grid(which="minor", axis="both", linestyle=":", linewidth=0.6, alpha=0.20)
    ax.set_axisbelow(True)

    ax.set_facecolor("#F7F9FC")
    fig.patch.set_facecolor("white")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Caixa de legendas horizontalizada flutuando abaixo do gráfico
    ax.legend(
        title="Algoritmos Analisados", title_fontsize=10, fontsize=9,
        loc="upper center", bbox_to_anchor=(0.5, -0.15),
        alignment="center", ncol=len(algoritmos), 
        frameon=True, fancybox=True, shadow=True
    )

    ax.set_xlim(-0.5, len(algoritmos) - 0.5)

    # Correção de limite vertical: adiciona uma folga de 30% no topo do maior nó
    # para que as palavras do subtítulo fiquem separadas das linhas de ordenação
    maior_tempo = max(tempos)
    ax.set_ylim(0, maior_tempo * 1.30)

    # Trava o título do contêiner do sistema operacional para manter o alinhamento
    fig.canvas.manager.set_window_title("Métricas de Desempenho - APS")

    plt.show()

# =====================================================================
# 4. DISPARO SEQUENCIAL DOS GRÁFICOS DA APS
# =====================================================================
print("Gerando gráficos comparativos finais para o relatório...")

# Gráfico 1: Cenário inversamente ordenado
criar_grafico(
    coluna_tempo="Inversamente ordenada", 
    titulo_situacao="Cenário Inicial: Dados Inversamente Ordenados (Pior Caso)"
)

# Gráfico 2: Cenário totalmente randômico
criar_grafico(
    coluna_tempo="Aleatória", 
    titulo_situacao="Cenário Inicial: Dados Totalmente Aleatórios (Caso Médio)"
)

print("Gráficos gerados com sucesso!")
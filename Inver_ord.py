import os
import pandas as pd
import numpy as np


#  GERAÇÃO CONTROLADA DE EXATAMENTE 20 MIL LINHAS NA MEMÓRIA

TOTAL_LINHAS = 20000

# Semente fixa para consistência dos dados numéricos gerados
np.random.seed(42)

print(f"Gerando banco de dados interno com exatamente {TOTAL_LINHAS} linhas...")

geocodigos = np.random.randint(3500000, 3600000, size=TOTAL_LINHAS)
nomes_municipios = [f"Municipio Academico {i}" for i in range(1, TOTAL_LINHAS + 1)]
areas_municipios = np.round(np.random.uniform(5.0, 12000.0, size=TOTAL_LINHAS), 4)
areas_unidades_conservacao = np.round(np.random.uniform(0.0, 600.0, size=TOTAL_LINHAS), 4)

# Monta o DataFrame base com a massa de dados completa
df = pd.DataFrame({
    "geocod": geocodigos,
    "municipio": nomes_municipios,
    "areaMunKm": areas_municipios,
    "areaUcKm": areas_unidades_conservacao
})

# Define a variável de coluna que o seu bloco utiliza
coluna = "areaMunKm"


#  SEU BLOCO DE CÓDIGO (ORDENAÇÃO DECRESCENTE DO PIOR CASO)

dados = df.sort_values(
    by=coluna,
    ascending=False
).to_dict("records")

print("\nPlanilha após ordenação decrescente (PIOR CASO - TROCA DE TODOS OS ELEMENTOS):")
print(pd.DataFrame(dados).head())

# Confirmação do tamanho total da estrutura na memória
print(f"...\n[INFO] Total de registros gerados e ordenados na estrutura: {len(dados)} linhas.")


#  SALVAMENTO DO ARQUIVO FÍSICO NO DISCO (ONDE PROCURAR)

# Define o caminho físico exato da sua subpasta no Windows
diretorio_saida = r"c:\Users\Vinic\OneDrive\Documentos\aps_EstruturadeDados_grafico\ineversamente_ordenada"
arquivo_final_csv = os.path.join(diretorio_saida, "baseDadosComFiltro_PiorCaso.csv")

# Cria a estrutura de pastas automaticamente caso não exista no OneDrive
if not os.path.exists(diretorio_saida):
    os.makedirs(diretorio_saida)

print(f"\n Gravando as 20 mil linhas decrescentes fisicamente no computador...")
# Exporta a estrutura organizada no formato CSV de alta performance
pd.DataFrame(dados).to_csv(arquivo_final_csv, index=False, sep=";", encoding="utf-8")

print("\n" + "="*85)
print("   🎉 ARQUIVO DE PIOR CASO GRAVADO COM SUCESSO! 🎉")
print("="*85)
print(f"Você pode procurar e abrir a planilha diretamente neste caminho do Windows:")
print(f"👉 {arquivo_final_csv}")
print("="*85)

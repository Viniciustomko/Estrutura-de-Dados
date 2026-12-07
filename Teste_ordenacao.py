import os
import pandas as pd
import numpy as np
import random

#  CRIAÇÃO DO ARQUIVO CSV COM 20 MIL LINHAS (VALORES VARIÁVEIS)

TOTAL_LINHAS = 20000
NOME_ARQUIVO_CSV = "baseDadosComFiltro_Aleatoria.csv"

# Caminho apontando diretamente para a subpasta aleatoria no seu Windows
DIRETORIO_DESTINO = r"c:\Users\Vinic\OneDrive\Documentos\aps_EstruturadeDados_grafico\aleatoria"
CAMINHO_COMPLETO_CSV = os.path.join(DIRETORIO_DESTINO, NOME_ARQUIVO_CSV)

# Cria a pasta e a subpasta no Windows automaticamente se elas não existirem
if not os.path.exists(DIRETORIO_DESTINO):
    print(f"Criando a subpasta de destino em: {DIRETORIO_DESTINO}")
    os.makedirs(DIRETORIO_DESTINO)

print(f"Gerando banco de dados estruturado com {TOTAL_LINHAS} registros diferentes...")

# NOTA: O 'np.random.seed' foi removido para garantir que as áreas mudem a cada execução
geocodigos = np.random.randint(3500000, 3600000, size=TOTAL_LINHAS)
nomes_municipios = [f"Municipio Academico {i}" for i in range(1, TOTAL_LINHAS + 1)]

# Gera números flutuantes de áreas completamente dinâmicos entre 5.0 e 12000.0 Km²
areas_municipios = np.round(np.random.uniform(5.0, 12000.0, size=TOTAL_LINHAS), 4)
areas_unidades_conservacao = np.round(np.random.uniform(0.0, 600.0, size=TOTAL_LINHAS), 4)

# Monta o DataFrame com os novos dados gerados
df_gerado = pd.DataFrame({
    "geocod": geocodigos,
    "municipio": nomes_municipios,
    "areaMunKm": areas_municipios,
    "areaUcKm": areas_unidades_conservacao
})

print(f"Gravando arquivo físico do CSV em: '{CAMINHO_COMPLETO_CSV}'...")
# Exporta como CSV usando ponto e vírgula como separador padrão internacional estável
df_gerado.to_csv(CAMINHO_COMPLETO_CSV, index=False, sep=";", encoding="utf-8")
print(f"✅ Sucesso! Arquivo CSV gravado fisicamente com {len(df_gerado)} linhas.")

#  CARREGAR E EXECUTAR O EMBARALHAMENTO ALEATÓRIO (CASO MÉDIO)

print("\nLendo o novo arquivo CSV para aplicar o embaralhamento do Caso Médio...")
df = pd.read_csv(CAMINHO_COMPLETO_CSV, sep=";", encoding="utf-8")

# Transforma o DataFrame em uma lista de dicionários para o seu algoritmo
dados_aleatorios = df.to_dict("records")

# Mistura todas as 20 mil linhas de forma randômica
random.shuffle(dados_aleatorios)

print("\nPlanilha após embaralhamento aleatório (Prévia dos primeiros registros):")
print(pd.DataFrame(dados_aleatorios).head())

print(f"...\n[INFO] Total de registros dinâmicos gerados e embaralhados: {len(dados_aleatorios)} linhas.")

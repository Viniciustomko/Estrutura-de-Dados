import os
import tkinter as tk
from tkinter import filedialog
import pandas as pd

def carregar_dados():
    """Abre uma janela para o usuário selecionar o arquivo Excel ou CSV

    e localiza a coluna de área e a pasta de origem de forma inteligente.
    """
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)  # Força a janela a abrir na frente

    print("Aguardando seleção do arquivo... (Verifique a janela aberta)")

    caminho_arquivo = filedialog.askopenfilename(
        title="Escolher arquivo do Excel ou CSV",
        filetypes=[
            ("Todos os formatos aceitos", "*.csv *.xlsx *.xls *.xlsm"),
            ("Arquivos de Texto CSV", "*.csv"),
            ("Arquivos do Excel", "*.xlsx *.xls *.xlsm"),
            ("Todos os arquivos", "*.*"),
        ],
    )

    if not caminho_arquivo:
        print("\n[Erro] Nenhum arquivo foi selecionado.")
        return None, None

    # Descobre a extensão do arquivo selecionado pegando o índice 1 da tupla
    extensao = os.path.splitext(caminho_arquivo)[1].lower()
    
    if extensao == ".csv":
        df = pd.read_csv(caminho_arquivo, sep=";", encoding="utf-8")
    else:
        df = pd.read_excel(caminho_arquivo)

    try:
        coluna = next(
            c for c in df.columns if str(c).strip().lower() == "areamunkm"
        )
    except StopIteration:
        print("\n[Aviso] A coluna 'areamunkm' não foi encontrada.")
        coluna = None

    return df, coluna


if __name__ == "__main__":
    df, coluna_area = carregar_dados()

    # Se o arquivo foi carregado com sucesso
    if df is not None:
        print("\n" + "=" * 50)
        print("📊 DADOS CARREGADOS COM SUCESSO!")
        print("=" * 50)

        linhas, colunas = df.shape
        print(f"🔹 Total de Registros (Linhas): {linhas:,}".replace(",", "."))
        print(f"🔹 Total de Atributos (Colunas): {colunas}")

        print("\n🔍 Visualização das primeiras 5 linhas:")
        print(df.head())

        if coluna_area:
            print("\n" + "=" * 50)
            print(f"📈 ANÁLISE DA COLUNA: '{coluna_area}'")
            print("=" * 50)

            df[coluna_area] = pd.to_numeric(df[coluna_area], errors="coerce")

            area_total = df[coluna_area].sum()
            area_media = df[coluna_area].mean()
            maior_area = df[coluna_area].max()
            menor_area = df[coluna_area].min()

            print(f"🔸 Área Total Somada: {area_total:,.2f} km²".replace(",", "X").replace(".", ",").replace("X", "."))
            print(f"🔸 Área Média:        {area_media:,.2f} km²".replace(",", "X").replace(".", ",").replace("X", "."))
            print(f"🔸 Maior Área:        {maior_area:,.2f} km²".replace(",", "X").replace(".", ",").replace("X", "."))
            print(f"🔸 Menor Área:        {menor_area:,.2f} km²".replace(",", "X").replace(".", ",").replace("X", "."))
        else:
            print("\n❌ Não foi possível gerar estatísticas pois a coluna de área não foi mapeada.")

        print("\n" + "=" * 50)

        print("\nGerando arquivo de texto com as 20.000 linhas...")

        # =====================================================================
        # SOLUÇÃO DEFINITIVA: Bloqueia a gravação dentro da pasta do script
        # =====================================================================
        # __file__ é uma variável do Python que sabe o caminho exato deste script.
        # os.path.dirname(__file__) extrai a pasta onde este script Carregardados01_comfiltro.py está salvo.
        pasta_do_script = os.path.dirname(os.path.abspath(__file__))
        
        # Amarramos o arquivo final estritamente dentro da pasta do script
        caminho_final_txt = os.path.join(pasta_do_script, "visualizacao_completa.txt")

        with open(caminho_final_txt, "w", encoding="utf-8") as f:
            f.write(df.to_string())

        print("✨ Concluído!")
        print(f"O arquivo foi gerado e salvo fixamente na pasta 'carregar_dados':")
        print(f"👉 {caminho_final_txt}")
        print("=" * 50)

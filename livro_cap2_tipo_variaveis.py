import pandas as pd
from pathlib import Path
from trampo_estatistica.analisar_colunas import *
from trampo_estatistica.primeira_analise import *
from trampo_estatistica.padronizar import *
from trampo_estatistica.apresentacao import *







"""
====================================
PRIMEIRA ANALISE
====================================
    definir CAMINHO_CSV_PADRAO
    identificar EXTENCAO da planilha (xlsx, xls, xlsm, csv, ods, tsv) com retorna_tipo_planilha(caminho: Path) -> str
    identificar ECODING e SEPARADOR da planilha

    primeira leitura da planilha
    renomear todas as colunas colocando no padrão de caixa baixa e sem caracter especial
    segunda leitura da planilha com as colunas renomeadas


    classificar por tipo de dados as colunas de forma manual, criando a lista CLASSIFICACAO_COLUNAS
"""


CAMINHO_CSV_PADRAO = Path(
    r"D:\Users\Nino\Desktop\Estatistica Basica - Pedro A. Morettin"
    r"\Dados_EB.xls"
)
EXTENSAO = retorna_tipo_planilha(CAMINHO_CSV_PADRAO)
SEPARADOR = primeira_analise.analisar_separador(CAMINHO_CSV_PADRAO)
ENCODING = primeira_analise.analisar_encoding(CAMINHO_CSV_PADRAO)
COLUNAS = [
    "id", 
    "estado_civil", 
    "grau_de_escolaridade", 
    "numero_filhos", 
    "qtd_salarios_minimos", 
    "idade_por_anos", 
    "idade_por_meses",
    "regiao_de_procedencia",
]

"""
====================================
Tabela 2.1 do Livro Estatística Básica - Pedro A. Morettin
====================================
"""

df_funcionarios = ler_planilha(
    caminho=CAMINHO_CSV_PADRAO,
    separador=SEPARADOR,
    encoding=ENCODING,
    colunas=COLUNAS,
    primeira_linha=2,
    cabecalho=None,
    aba="Tabela 2.1",
)

"""
====================================
COLUNAS RENOMEADAS
====================================
"""
CLASSIFICACAO_COLUNAS = [
    "quantitativa discreta", 
    "qualitativa nominal", 
    "qualitativa ordinal", 
    "quantitativa discreta", 
    "quantitativa contínua", 
    "quantitativa discreta", 
    "quantitativa discreta", 
    "qualitativa nominal",
]

TIPO = tipo_dado(df_funcionarios)

df_metadados_funcionarios = pd.DataFrame(
    pd.DataFrame({
        "variavel": COLUNAS,
        "classificacao": CLASSIFICACAO_COLUNAS,
        "tipo": TIPO,
    })
    .set_index("variavel")
)

imprime(df_metadados_funcionarios,"METADADOS",salvar=True)
imprime(df_funcionarios,"DADOS",salvar=True)

texto = retorna_json(df_metadados_funcionarios, df_funcionarios)
print(texto)



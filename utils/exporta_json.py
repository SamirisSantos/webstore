# ============================================================
# Projeto: PL01
# Descrição: Extração de dados via API
#
# Curso: Análise de Dados
# Módulo: Linguagens de scripting e linha de comandos
# Instituição: CEASE Digital
#
# Aluna:
#   - Samiris Santos
#
# exporta_json.py
# Ficheiro de exportação: guarda todos os dados da BD num JSON
#
# ============================================================

#Importação biblioteca
import json
from decimal import Decimal
from mysql.connector import Error as ErroMySQL

#Importação modulo
from db.database import consultar
from utils.config import JSON_EXPORT_PATH

TABELAS = ["categorys", "brands", "products", "reviews"]

def converte_dados(valor):
	#Converte decima e datas
	if isinstance(valor, Decimal):
		return float(valor)
	return str(valor)

def exporta_json():
	#Exporta todas as tabelas para o ficheiro Json
	try:
		dados = {}
		for tabela in TABELAS:
			dados[tabela] = consultar(f"SELECT * FROM {tabela}")
		with open(JSON_EXPORT_PATH, "w", encoding="utf-8") as ficheiro:
			json.dump(dados, ficheiro, indent=4, ensure_ascii=False, default=converte_dados)
	except (ErroMySQL, OSError) as erro:
		return False, f"Erro ao exportar: {erro}"

	total = sum(len(linhas) for linhas in dados.values())
	return True, f"Dados exportados para {JSON_EXPORT_PATH} ({total} registos)"

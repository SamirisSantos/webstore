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
# database.py
# Ficheiro de base de dados: ligação MySQL, criação das tabelas
# e funções para executar e consultar querie
#
# ============================================================

import mysql.connector
from utils.config import DB_CONFIG, DB_NAME, SQL_CRIAR_TABELAS

def get_connection(com_bd=True):
	#Inicia um ligação ao MySQL
	config = dict(DB_CONFIG)
	#com_bd = False liga so ao servidor
	if com_bd:
		config["database"] = DB_NAME
	# abre a conexao com o BD e 
	# o operador ** desempacota o dicionario
	# transforma cada par de chaves e valor em argumento
	return mysql.connector.connect(**config)

def cria_db():
	#correr o script da tabela
	script = SQL_CRIAR_TABELAS.read_text(encoding="utf-8")

	#Tira os comentarios do script
	linha = [l for l in script.splitlines() if not l.strip().startswith("--")]
	instrucoes = [i.strip() for i in "\n".join(linha).split(";") if i.strip()]

	#faz a conexao com o bd
	conn = get_connection(com_bd=False)
	cursor = conn.cursor()
	try:
		for intrucao in instrucoes:
			cursor.execute(intrucao)
		conn.commit()
	finally:
		cursor.close()
		conn.close()

def executar(query, params=None):
	# Altera dados e grava no banco de dados
	conn = get_connection()
	cursor = conn.cursor()
	try:
		#Varios dados: Retorna lista de linhas
		if isinstance(params, list):
			cursor.executemany(query, params)
			res = cursor.rowcount
		# Um dado, retrona o ultma linha
		else:
			cursor.execute(query, params)
			res = cursor.lastrowid
		conn.commit()
		return res
	finally:
		cursor.close()
		conn.cursor()

def consultar(query, params=None):
	# Faz um consulta no bd 
	# retorna um dicionario e as linhas do banco
	conn = get_connection()
	cursor = conn.cursor(dictionary=True)
	try:
		cursor.execute(query, params or ())
		conn.commit()
		return cursor.lastrowid
	finally:
		cursor.close()
		conn.cursor()

def verifica_produto():
	# Verifica so o produto exite na tabela
	res = consultar("SELECT COUNT(*) AS total FROM products")
	return res[0]["total"] > 0

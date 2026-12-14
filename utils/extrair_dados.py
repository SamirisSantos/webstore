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
# extrair_dados.py
# Ficheiro de extração de dados pela API
# e inserção dos dados em BD
#
# ============================================================

# Importação das bibliotecas
import requests
from datetime import datetime
from mysql.connector import Error as ErroMySQL
# Importação dos modulos 
from db.database import *
from utils.config import API_PRODUCT_URL, CAMPOS_PRODUCT

def obter_products():
	#Pedi os produtos para a API e retorna a lista
	# LIMITE = 0, retorna todos os produtos
	res = requests.get(f"{API_PRODUCT_URL}?limit=0")
	res.raise_for_status()
	return res.json()["products"]

def filtro_campos(produto):
	# buscar os campos definido em 1, 
	# e definido em CAMPOS_PRODUCTO em config
	produtos_filtrados = {}
	
	for campo in CAMPOS_PRODUCT:
		valor = produto.get(campo)
		produtos_filtrados[campo] = valor
	
	return produtos_filtrados

def formata_data(data_dados):
	if not data_dados:
		return None
	data = datetime.fromisoformat(data_dados.replace("Z", "+00:00"))
	return data.strftime("%Y-%m-%d %H:%M:%S")

def obter_categoria(slug, cache):
	# Busca o id da categoria; se não existir, cria
	if slug not in cache:
		linhas = consultar(
			"SELECT id_category FROM categorys WHERE slug = %s",
			(slug,)
		)
		if linhas:
			cache[slug] = linhas[0]["id_category"]
		else:
			nome = slug.replace("-", " ").title()
			cache[slug] = executar(
				"INSERT INTO categorys (slug, name) VALUES (%s, %s)",
				(slug, nome)
			)
	return cache[slug]

def obter_brand(nome, cache):
	 # Busca o id da marca; se não existir, cria
	if not nome:
		return None
	if nome not in cache:
		linhas = consultar(
			"SELECT id_brand FROM brands WHERE name = %s",
			(nome,)
		)
		if linhas:
			cache[nome] = linhas[0]["id_brand"]
		else:
			cache[nome] = executar(
				"INSERT INTO brands (name) VALUES (%s)",
				(nome,)
			)
	return cache[nome]

def extrair_dados():
	# Extrai os dados da API para a BD

	if verifica_produto():
		return False, "A base de dados já tem produtos"

	try:
		produtos = obter_products()
	except requests.RequestException:
		return False, "Erro ao conectar à API"

	cache_cat = {}
	cache_brand = {}
	total_reviews = 0

	try:
		for produto in produtos:
			p = filtro_campos(produto)

			id_cat = obter_categoria(p["category"], cache_cat)
			id_brand = obter_brand(p["brand"], cache_brand)

			executar(
				"""INSERT INTO products
				(id, title, description, price, id_category, id_brand)
				VALUES (%s, %s, %s, %s, %s, %s)""",
				(
					p["id"],
					p["title"],
					p["description"],
					p["price"],
					id_cat,
					id_brand
				)
			)
		  # Prepara as reviews para inserção
			reviews = [
				(
					p["id"],
					r["rating"],
					r.get("comment"),
					formata_data(r.get("date")),
					r.get("reviewerName"),
					r.get("reviewerEmail"),
				)
				for r in (p["reviews"] or [])
			]
			if reviews:
				executar(
					"""INSERT INTO reviews
					(id_product, rating, comment, data,
					name_reviewer, email_reviewer)
					VALUES (%s, %s, %s, %s, %s, %s)""",
					reviews
				)
				total_reviews += len(reviews)
	except ErroMySQL as erro:
		print(f"Erro MySQL: {erro}")
		return False, "Erro na base de dados"
	return True, (
		f"Extração concluída: {len(produtos)} produtos e "
		f"{total_reviews} reviews adicionados"
	)
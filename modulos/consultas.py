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
# consultas.py
# Ficheiro responsável pela consulta e listagem de produtos,
# incluindo pesquisas por marca, categoria e intervalo de preços,
# consulta de reviews e respetivas avaliações (ratings)
#
# ============================================================

#Importação modulo
from db.database import consultar, executar

# As funções retorna dicionários
# Listagem de todos os produtos
def listagem_prod():
	return consultar(""" SELECT p.title, p.description, p.price,
				c.name AS category, b.name AS brand
				FROM products p
				JOIN categorys c ON p.id_category = c.id_category
				LEFT JOIN brands b ON p.id_brand = b.id_brand
				ORDER BY p.title""")

# Consulta de todos os dados de um produto
def verificar_dados_prod(id_prod):
	res = consultar(""" SELECT p.id, p.title, p.description, p.price,
				c.name AS category, b.name AS brand
				FROM products p
				JOIN categorys c ON p.id_category = c.id_category
				LEFT JOIN brands b ON p.id_brand = b.id_brand
				WHERE p.id = %s""", (id_prod,))
	return res[0] if res else None


# Consulta dos reviews de um produto específico
def reviews_prod(id_prod):
	return consultar(""" SELECT rating, comment, data, name_reviewer, email_reviewer
				FROM reviews
				WHERE id_product = %s
				ORDER BY data""", (id_prod,))

# Listar produtos por uma determinada brand
def produtos_brand(nome_brand):
	return consultar(
		"""SELECT p.title, p.description, p.price,
				  c.name AS category,
				  b.name AS brand
		FROM products p
		JOIN categorys c ON p.id_category = c.id_category
		JOIN brands b ON p.id_brand = b.id_brand
		WHERE b.name = %s
		ORDER BY p.title""",
		(nome_brand,))

# Listar produtos por uma determinada categoria
def produtos_categoria(categoria):
	return consultar(
		"""SELECT p.title, p.description, p.price,
				  c.name AS category,
				  b.name AS brand
		   FROM products p
		   JOIN categorys c ON p.id_category = c.id_category
		   LEFT JOIN brands b ON p.id_brand = b.id_brand
		   WHERE c.name = %s
		   ORDER BY p.title""",
		(categoria,)
	)

# Listar todos os produtos cujo preço
# esteja compreendido num determinado intervalo
def produtos_preco(preco_min, preco_max):
	return consultar("""SELECT title, price
				FROM products
				WHERE price BETWEEN %s AND %s
				ORDER BY price""", (preco_min, preco_max),)

# Listar o nome de todos os produtos e respetivo rating
def produtos_rating():
	return consultar("""SELECT p.title, ROUND(AVG(r.rating), 2) AS rating
				FROM products p
				LEFT JOIN reviews r ON r.id_product = p.id
				GROUP BY p.id, p.title
				ORDER BY p.title""")

# Listar todos os reviews de um user
def reviews_user(nome):
	return consultar("""SELECT p.title AS product, r.rating, r.comment, r.data
				FROM reviews r
				JOIN products p ON r.id_product = p.id
				WHERE r.name_reviewer = %s
				ORDER BY r.data""", (nome,),)
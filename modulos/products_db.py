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
# produto_db.py
# Ficheiro de gestão de produto na BD
# lista, insere e remove produtos
#
# ============================================================

#Importação modulo
from db.database import consultar, executar

def listar_produto():
	#lista os produtos
	return consultar(
		""" SELECT p.id, p.title, p.description, p.price,
				c.name AS category, b.name AS brand
				FROM products p
				JOIN categorys c ON p.id_category = c.id_category
				LEFT JOIN brands b ON p.id_brand = b.id_brand
				ORDER BY p.id
		""")

def inserir_produto(titulo, descricao, preco, id_cat, id_brand=None):
	#Insere um novo produto
	#Verifica se a categoria á esta cadastrada
	if not consultar(" SELECT id_catery FROM categorys WHERE id_category = %s", (id_cat)):
		return False, "Categoria não existe"
	if id_brand is not None and not consultar("SELECT id_brand FROM brands WHERE id_brand = %s", (id_brand)):
		return False, "Brand não existe"
	
	# Usa o maior id + 1 do produto, pois ele foi exportado pelo API
	res = consultar("SELECT MAX(id) AS maior FROM products")
	novo_id = (res[0]["maior"] or 0) + 1

	executar(""" INSERT INTO products (id, title, description, price, id_category, id_brand)
			VALUES (%s, %s, %s, %s, %s, %s)
			""", 
			(novo_id, titulo, descricao, preco, id_cat, id_brand))
	return True, "Produto inserido com sucesso"

def remove_produto(id_prod):
	#Remove o produto e as reviews do produto tambem
	if not consultar("SELECT id FROM products WHERE id = %s", (id_prod,)):
		return False, "Produto não encontrado"
	executar("DELETE FROM products WHERE id = %s", (id_prod,))
	return True, "Produto removido com sucesso"

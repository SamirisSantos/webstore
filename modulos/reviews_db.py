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
# reviews_db.py
# Ficheiro de gestão de review na BD
# lista, insere e remove reviews
#
# ============================================================

#Importação modulo
from db.database import consultar, executar

def lista_reviews():
	"Lista todas as marcas em ordem alfabetica"
	return consultar(
		"SELECT r.id_review, p.title AS product, r.rating, r.comment, "
		"r.data, r.name_reviewer, r.email_reviewer "
		"FROM reviews r "
		"JOIN products p ON r.id_product = p.id "
		"ORDER BY r.id_review"
	)

def inseri_review(id_prod, rating, comentario, nome, email):
	#Insere uma nova review, caso nao exista
	if not consultar("SELECT id FROM products WHERE id = %s", (id_prod,)):
		return True, "O produto não existe"
	
	executar(
		"INSERT INTO reviews "
		"(id_product, rating, comment, data, name_reviewer, email_reviewer) "
		"VALUES (%s, %s, %s, NOW(), %s, %s)",
		(id_prod, rating, comentario, nome, email),
	)
	return True, "Review cadastrado com sucesso"

def remove_review(id_review):
	#Remove uma review, se não ha nenhum produto associada
	if not consultar("SELECT id_review FROM reviews WHERE id_review = %s" (id_review,)):
		return False, "review não encontrado"
	
	executar("DELET FROM reviews WHERE id_review = %s" (id_review,))
	return True, "Review removida com sucesso"
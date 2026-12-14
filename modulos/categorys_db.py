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
# categorys_db.py
# Ficheiro de gestão de categoria na BD
# lista, insere e remove categorias
#
# ============================================================

#Importação modulo
from db.database import consultar, executar

def lista_categorias():
	#Lista todas as categorias em ordem alfabetica
	return consultar ("SELECT id_category, slug, name FROM categorys ORDER BY name")

def inseri_categoria(nome):
	#Insere um categoria nova e o slug é gerado a partir do nome da categoria
	slug = nome.lower().replace(" ", "-")

	#Verifica se a categoria ja existe
	if consultar("SELECT id_category FROM categorys WHERE name = %s", (nome,)):
		return False, "Categoria já existe"
	
	#Se não adiciona categoira
	executar("INSERT INTO categorys (slug, name) VALUES (%s, %s)", (slug, nome))
	return True, "Categoria cadastrada com sucesso"


def remove_categoria(id_cat):
	#Remove um categoria existente
	#Verifica se a categoria existe
	if not consultar("SELECT id_category FROM categorys WHERE id_category = %s", (id_cat,)):
		return False, "Categoria não encontrada"
	
	executar("DELETE FROM categorys WHERE id_category = %s", (id_cat,))
	return True, "Categoria removida com sucesso"
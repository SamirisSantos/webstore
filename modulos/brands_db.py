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
# brands_db.py
# Ficheiro de gestão de brand na BD
# lista, insere e remove brands
#
# ============================================================

#Importação modulo
from db.database import consultar, executar

def lista_brands():
	"Lista todas as marcas em ordem alfabetica"
	return consultar("SELECT id_brand, name FROM brands ORDER BY name")

def inseri_brand(nome):
	#Insere uma nova brand, caso nao exista
	if consultar("SELECT id_brand FROM brands WHERE name = %s", (nome,)):
		return False, "Essa brand já existe"
	
	executar("INSERT INTO brands (name) VALUES (%s)", (nome,))
	return True, "Brand cadastrado com sucesso"

def remove_brand(id_brand):
	#Remove uma brand, se não ha nenhum produto associada
	#Verifica se a Brand existe
	if not consultar("SELECT id_brand FROM brands WHERE id_brand = %s",(id_brand,)):
		return False, "Brand não encontrada"

	# Verifica se existem produtos associados à Brand
	if consultar("SELECT id FROM products WHERE id_brand = %s",(id_brand,)):
		return False, "Não foi possível remover: existem produtos associados"

	# Remove a Brand
	executar("DELETE FROM brands WHERE id_brand = %s",(id_brand,))
	return True, "Brand removida com sucesso"

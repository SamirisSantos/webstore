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
# aux_menus.py
# Ficheiro de funções auxiliares para o menu
#
# ============================================================

#Importação bibliotecas
from beaupy import select, confirm

# Importação dos módulos da aplicação
from modulos.products_db import *
from modulos.categorys_db import *
from modulos.brands_db import *
from modulos.reviews_db import *
from modulos.consultas import *
from utils.validacao import *

def menu(titulo, opcoes):
	limpar()
	print(f"-----------{titulo}-----------")
	return select(opcoes)

def pausa():
	input("\n Clique Enter para continuar")

def ver_registro(registros):
	#Mostra uma lista de dicionarios
	if not registros:
		print("Sem resultados")
		return
	for registro in registros:
		partes = []
		for chave, valor in registro.items():
			if valor is None:
				valor = "-"
			partes.append(f"{chave}: {valor}")
		print(" | ".join(partes))
	print(f"\nTotal: {len(registros)}")

def confirmar(msm, remover, id_registro):
	#Pergunta o usuario se tem certeze de excluir um registro no BD
	if confirm(msm):
		sucesso, txt = remover(id_registro)
	else:
		print("Ação cancelada")

def escolhe_cat():
	#Mostra as categorias numa lista e devolve o id da escolhida 
	categorias = lista_categorias()
	if not categorias:
		print("Ainda não há categorias. Insira uma categoria primeiro.")
		return None

	print("\nEscolha a categoria:")
	indice = select([c["name"] for c in categorias], return_index=True)
	if indice is None:
		return None
	return categorias[indice]["id_category"]

def escolhe_brand():
	#Mostra as marcas numa lista e devolve o id da escolhida (ou None)
	brand = lista_brands()

	print("\nEscolha a marca:")
	indice = select(["(sem marca)"] + [m["name"] for m in brand], return_index=True)

	# Esc ou "(sem marca)" = produto sem marca
	if indice is None or indice == 0:
		return None
	return brand[indice - 1]["id_brand"]

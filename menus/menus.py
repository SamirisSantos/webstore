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
# menus.py
# Ficheiro de menus: menu principal
#
# ============================================================

#Importação bibliotecas
import beaupy 

# Importação dos módulos da aplicação
from utils.exporta_json import exporta_json
from utils.extrair_dados import extrair_dados
from utils.validacao import *
from menus.aux_menus import *

def escolher(opcoes):
	"""Mostra uma lista Beaupy e devolve o índice escolhido (None se Esc)."""
	return beaupy.select(
		opcoes,
		cursor=">",
		cursor_style="green",
		return_index=True,
	)

def menu_produtos():
	menu = [
		"1 - Listar produtos",
		"2 - Inserir produto",
		"3 - Remover produto",
		"4 - Voltar",
	]
	limpar()
	while True:
		print()
		print("GESTÃO - PRODUTOS")
		indice = escolher(menu)

		if indice is None:
			break

		op = indice + 1

		match op:
			case 1:
				print("Listar produtos")
				ver_registro(listar_produto())
			case 2:
				print("Inserir produto")
				titulo = validar_texto("Título: ", 255)
				descricao = validar_texto("Descrição: ")
				preco = validar_decimal("Preço: ")
				id_categoria = escolhe_cat()
				if id_categoria is None:
					print("Inserção cancelada.")
				else:
					id_brand = escolhe_brand()
					sucesso, msg = inserir_produto(
						titulo, descricao, preco, id_categoria, id_brand
					)
					print(msg)
			case 3:
				print("Remover produto")
				id_produto = validar_inteiro("ID do produto a remover: ", 1)
				confirmar(
					f"Tem a certeza que quer remover o produto {id_produto}? "
					"As reviews dele também serão apagadas.",
					remove_produto,
					id_produto,
				)
			case 4:
				break


def menu_categorias():
	menu = [
		"1 - Listar categorias",
		"2 - Inserir categoria",
		"3 - Remover categoria",
		"4 - Voltar",
	]
	limpar()
	while True:
		print()
		print("GESTÃO - CATEGORIAS")
		indice = escolher(menu)

		if indice is None:
			break

		op = indice + 1

		match op:
			case 1:
				print("Listar categorias")
				ver_registro(lista_categorias())
			case 2:
				print("Inserir categoria")
				nome = validar_texto("Nome da categoria: ", 100)
				sucesso, msg = inseri_categoria(nome)
				print(msg)
			case 3:
				print("Remover categoria")
				ver_registro(lista_categorias())
				id_categoria = validar_inteiro("ID da categoria a remover: ", 1)
				confirmar(
					f"Tem a certeza que quer remover a categoria {id_categoria}?",
					remove_categoria,
					id_categoria,
				)
			case 4:
				break


def menu_brand():
	menu = [
		"1 - Listar Brands",
		"2 - Inserir Brand",
		"3 - Remover Brand",
		"4 - Voltar",
	]
	limpar()
	while True:
		print()
		print("GESTÃO - BRANDS")
		indice = escolher(menu)

		if indice is None:
			break

		op = indice + 1

		match op:
			case 1:
				print("Listar brands")
				ver_registro(lista_brands())
			case 2:
				print("Inserir brand")
				nome = validar_texto("Nome da brand: ", 100)
				sucesso, msg = inseri_brand(nome)
				print(msg)
			case 3:
				print("Remover brand")
				ver_registro(lista_brands())
				id_brand = validar_inteiro("ID da brand a remover: ", 1)
				confirmar(
					f"Tem a certeza que quer remover a brand {id_brand}?",
					remove_brand,
					id_brand,
				)
			case 4:
				break


def menu_reviews():
	menu = [
		"1 - Listar reviews",
		"2 - Inserir review",
		"3 - Remover review",
		"4 - Voltar",
	]
	limpar()
	while True:
		print()
		print("GESTÃO - REVIEWS")
		indice = escolher(menu)

		if indice is None:
			break

		op = indice + 1

		match op:
			case 1:
				print("Listar reviews")
				ver_registro(lista_reviews())
			case 2:
				print("Inserir review")
				id_produto = validar_inteiro("ID do produto: ", 1)
				rating = validar_inteiro("Rating (1 a 5): ", 1, 5)
				comentario = validar_texto("Comentário: ", 500)
				nome = validar_texto("O seu nome: ", 100)
				email = validar_email("O seu email: ")
				sucesso, msg = inseri_review(
					id_produto, rating, comentario, nome, email
				)
				print(msg)
			case 3:
				print("Remover review")
				id_review = validar_inteiro("ID da review a remover: ", 1)
				confirmar(
					f"Tem a certeza que quer remover a review {id_review}?",
					remove_review,
					id_review,
				)
			case 4:
				break

def menu_gestao():
	menu = [
		"1 - Produtos",
		"2 - Categorias",
		"3 - Brands",
		"4 - Reviews",
		"5 - Voltar",
	]
	limpar()
	while True:
		print()
		print("GESTÃO DE REGISTOS")
		indice = escolher(menu)

		# Esc volta ao menu anterior
		if indice is None:
			break

		op = indice + 1

		match op:
			case 1:
				menu_produtos()
				limpar()
			case 2:
				menu_categorias()
				limpar()
			case 3:
				menu_brand()
				limpar()
			case 4:
				menu_reviews()
				limpar()
			case 5:
				break

def menu_consultas():
	pass

def menu_consultas():
	menu = [
		"1 - Listar todos os produtos",
		"2 - Dados de um produto",
		"3 - Reviews de um produto",
		"4 - Produtos por brand",
		"5 - Produtos por categoria",
		"6 - Produtos por intervalo de preço",
		"7 - Produtos e rating",
		"8 - Reviews de um utilizador",
		"9 - Voltar",
	]
	limpar()
	while True:
		print()
		print("CONSULTAS")
		indice = escolher(menu)

		if indice is None:
			break

		op = indice + 1

		match op:
			case 1:
				print("Listar todos os produtos")
				ver_registro(listagem_prod())
			case 2:
				print("Dados de um produto")
				id_produto = validar_inteiro("ID do produto: ", 1)
				produto = verificar_dados_prod(id_produto)
				if produto:
					ver_registro([produto])
				else:
					print("Produto não encontrado.")
			case 3:
				print("Reviews de um produto")
				id_produto = validar_inteiro("ID do produto: ", 1)
				ver_registro(reviews_prod(id_produto))
			case 4:
				print("Produtos por brand")
				brand = lista_brands()
				if brand:
					print("Escolha a brand:")
					escolha = escolher([m["name"] for m in brand])
					if escolha is not None:
						ver_registro(produtos_brand(brand[escolha]["name"]))
				else:
					print("Ainda não há brand.")
			case 5:
				print("Produtos por categoria")
				categorias = lista_categorias()
				if categorias:
					print("Escolha a categoria:")
					escolha = escolher([c["name"] for c in categorias])
					if escolha is not None:
						ver_registro(
							produtos_categoria(categorias[escolha]["name"])
						)
				else:
					print("Ainda não há categorias.")
			case 6:
				print("Produtos por intervalo de preço")
				preco_min, preco_max = validar_intervalo_preco()
				ver_registro(produtos_preco(preco_min, preco_max))
			case 7:
				print("Produtos e rating")
				ver_registro(produtos_rating())
			case 8:
				print("Reviews de um utilizador")
				nome = validar_texto("Nome do utilizador: ", 100)
				ver_registro(reviews_user(nome))
			case 9:
				break

def menu_principal():
	menu = [
		"1 - Extrair dados da API",
		"2 - Gestão de registos",
		"3 - Consultas",
		"4 - Exportar para JSON",
		"5 - Sair",
	]
	limpar()
	while True:
		print()
		print("MENU PRINCIPAL")
		indice = escolher(menu)

		# Caso o utilizador carregue em Esc o programa fecha
		if indice is None:
			print("A sair ...")
			break

		op = indice + 1

		match op:
			case 1:
				print("A extrair dados, aguarde ...")
				sucesso, msg = extrair_dados()
				print(msg)
			case 2:
				menu_gestao()
				limpar()
			case 3:
				menu_consultas()
				limpar()
			case 4:
				print("A exportar para JSON ...")
				sucesso, msg = exporta_json()
				print(msg)
			case 5:
				print("A sair ...")
				break


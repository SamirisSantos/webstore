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
# validacao.py
# Ficheiro de validacao de inputs
#
# ============================================================

#Importação de bibliotecas
import os
import platform
from datetime import datetime

def limpar():
	if platform.system() == 'Windows':
		os.system('cls')
	else:
		os.system('clear')

def validar_inteiro(text, minimo=None, maximo=None):
	#Valida se a entrada do usuário é um inteiro positivo valido,
	#Caso tenha quantidade limite, 
	# como: quantidade de assentos e quantidade pessoas por reserva
	while True:
		value = input(text).strip()

		# Aqui verifica se o input é um numero,
		# Não aceita caracteres, espacos e numero decimais
		# isdecimal() é uma função que verifica ss os caracteres são numero entre 0 e 9
		if not value.isdecimal():
			print("Valor inválido")
			continue
		
		#Converte o str do input para int
		num = int(value)

		# Caso o valor tenha um limite de maximo e minino,
		# essa condição valida isso,
		# como o valor minino de pessoa para reserva é 1 e maximo é 8
		# mas se nao exista o limite, o valor default é none
		if minimo is not None and num < minimo:
			print (f"Insira o valor igual ou maior que: {minimo}")
		elif maximo is not None and num > maximo:
			print (f"Insira o valor igual ou menor que: {maximo}")
		else:
			return num

def validar_decimal(text):
	#Recebe qualquer tipo de entrada de decimal, com virgula ou ponto
	#Como por exemplo 5.4 ou 5,4
	#Garantido a usabildade do sistema
	#Tambem tratando antes de importar no banco de dados
	#A função tambem valida se o decimal é um monetário positivo válido
	while True:
		#replace() é uma função que troca um caractere por outro caractere
		value = input(text).strip().replace(",",".")
		
		#Separa as partes do numero.Ex: 12.50 -> ['12', '50']
		parts = value.split(".")

		#Verificar um numero compatível com sistema monetário
		
		#Primeiro etapa: verifica existir apenas um separado, é invalido 12.39.2
		if len(parts) > 2:
			#print("Invalid value")
			print("Valor inválido")
			#o continue garante uma nova tentativa ao utilizador
			continue
		
		#Segunda etapa: verificar se a parte inteira é um numero positivo
		if not parts[0].isdecimal():
			print("Valor inválido")
			continue

		#Terceira etapa: verificar se a parte decimal tem apenas dois digitos e digitos são validos
		if len(parts) == 2:
			if not parts[1].isdecimal():
				print("Valor inválido")
				continue
			if len(parts[1]) > 2:
				print("Valor inválido")
				continue
		
		#Quarta etapa: limitar o tamanho do valor,
		# para evitar OverflowError no banco de dados:
		# limite o float = 1.7976931348623157e+308
		# teste import sys print(sys.float_info.max)
		if len(parts[0]) > 8:
			print("Valor muito grande")
			continue

		#Depois de tratar todo o numero vamos converte para float
		return float(value)
	
def validar_email(text):
	#Valida o email do cliente
	while True:
		value = validar_texto(text)
		#Verifica se o email tem os elementos básicos
		if " " in value or "@" not in value:
			print("Email inválido.")
			continue

		parts = value.split("@")
		if len(parts) != 2 or not parts[0] or "." not in parts[1]:
			print("Email inválido.")
			continue

		domain = parts[1].split(".")
		if any(not part for part in domain):
			print("Email inválido.")
			continue
		return value
	
def validar_texto(text, max=None):
	#Solicita um texto que nao esteja vazio,
	# enquanto for vazio repeti a pergunta ate da um texto valido
	while True:
		#strip() é uma função que remove espaços extras inicias e finais
		#assim temos uma melhoria em armazenamento no banco de dados
		#tambem melhoria de experiencia de utilizadores e duplicidade de dados
		value = input(text).strip()
		# Se o campo não for vazio, retorna a entrada valida e tratada
		if not value:
			print("Preencha o campo vazio")
		elif max is not None and len(value) > max:
			print(f"Máximo de {max} caracteres.")
		else:
			return value

def validar_intervalo_preco():
	while True:
		preco_min = validar_decimal("Preço mínimo: ")
		preco_max = validar_decimal("Preço máximo: ")
		if preco_min <= preco_max:
			return preco_min, preco_max
		print("O preço mínimo não pode ser maior que o máximo.")
		

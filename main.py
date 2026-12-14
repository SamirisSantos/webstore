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
# main.py
# Ficheiro principal do programa
#
# ============================================================

#Importação bibliotecas
from mysql.connector import Error

from db.database import cria_db
from menus.menus import menu_principal
from menus.aux_menus import *


def main():
	try:
		# Cria a base de dados e as tabelas
		cria_db()
	except Error as erro:
		print(f"Não foi possível ligar ao MySQL: {erro}")
		print("Verifique se o servidor está ligado e se a variável DB_PASSWORD está definida.")
		return

	menu_principal()

# Garante que a função main() só é executada quando este ficheiro
# é iniciado diretamente, evitando a sua execução automática
# quando o ficheiro é importado por outro módulo.
if __name__ == "__main__":
	main()

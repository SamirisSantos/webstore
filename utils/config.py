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
# config.py
# Ficheiro de configuração: URL da API, caminhos e nome da BD
#
# ============================================================

import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega as variáveis do ficheiro .env
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Testar carregamento do .env
#print("DB_HOST:", os.getenv("DB_HOST"))
#print("DB_USER:", os.getenv("DB_USER"))
#print("DB_PASSWORD carregada:", bool(os.getenv("DB_PASSWORD")))

# Pasta do banco de dados
DATA_DIR = BASE_DIR / "db"
# Verifica se tem uma pasta com o banco de dados
DATA_DIR.mkdir(exist_ok=True)
SQL_CRIAR_TABELAS = DATA_DIR / "criar_tabelas.sql"

# Json
JSON_DIR = BASE_DIR / "json"
JSON_DIR.mkdir(exist_ok=True)
JSON_EXPORT_PATH = JSON_DIR / "webstore.json"

#Base de ados
DB_NAME = "Webstore"
DB_CONFIG = {
	"host": os.getenv("DB_HOST", "localhost"),
	"port": int(os.getenv("DB_PORT", "3306")),
	"user": os.getenv("DB_USER", "root"),
	"password": os.getenv("DB_PASSWORD", "")
}

#API
API_BASE_URL = "https://dummyjson.com"
API_PRODUCT_URL = f"{API_BASE_URL}/products"

#Campos que do dicionário desenvolvido pela API
CAMPOS_PRODUCT = [
	"id",
	"title",
	"description",
	"category",
	"price",
	"brand",
	"reviews",
]

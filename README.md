# Webstore
 
## Sobre o projeto
 
Este projeto foi desenvolvido durante o módulo de Linguagens de Scripting e Linha de Comandos, integrado no curso de Análise de Dados da CEASE Digital.
 
O objetivo é desenvolver uma aplicação em Python que extrai os produtos de uma webstore através da API [DummyJSON](https://dummyjson.com/) e os guarda numa base de dados relacional MySQL.
 
A aplicação permite gerir os registos, consultar os dados através de diferentes critérios e exportar toda a informação para um ficheiro JSON, tudo através de um menu interativo no terminal.
 
## Funcionalidades
 
A aplicação permite:
 
* **Extração via API:** obter os produtos da API e guardar apenas os campos necessários (id, title, description, category, price, brand e reviews).
* **Base de dados relacional:** guardar os dados em MySQL, em 4 tabelas relacionadas (products, categorys, brands e reviews).
* **Extração única:** evitar dados duplicados, porque a extração só é feita quando a base de dados ainda não tem produtos.
* **Gestão de registos:** listar, inserir e remover registos de produtos, categorias, marcas e reviews, com confirmação antes de remover.
* **Menu interativo:** navegar por menus e submenus com o Beaupy.
* **Consultas:**
  * Listar todos os produtos
  * Consultar todos os dados de um produto
  * Consultar as reviews de um produto
  * Listar produtos por marca
  * Listar produtos por categoria
  * Listar produtos dentro de um intervalo de preços
  * Listar o nome dos produtos e o respetivo rating (média das reviews)
  * Listar as reviews de um utilizador
* **Exportação:** exportar todos os dados da base de dados para JSON.
* **Validação de dados:** validar os valores introduzidos pelo utilizador.
 
## Tecnologias utilizadas
 
* Python
* Requests
* MySQL (mysql-connector-python)
* BeauPy
* JSON
 
## Estrutura do projeto
 
```
webstore/
│
├── main.py                  # Ponto de entrada: cria a BD e abre o menu
├── requirements.txt         # Dependências do projeto
├── README.md                # Documentação do projeto
│
├── api/
│   └── extracao.py          # Pedido à API DummyJSON
│
├── db/
│   ├── database.py          # Ligação ao MySQL e execução de queries
│   └── criar_tabelas.sql    # Criação da base de dados e das tabelas
│
├── modulos/
│   ├── products_db.py       # Listar, inserir e remover produtos
│   ├── categorys_db.py      # Listar, inserir e remover categorias
│   ├── brands_db.py         # Listar, inserir e remover marcas
│   ├── reviews_db.py        # Listar, inserir e remover reviews
│   └── consultas.py         # Consultas aos dados registados
│
├── menus/
│   ├── menus.py             # Menu principal e submenus (Beaupy)
│   └── aux_menus.py         # Funções auxiliares dos menus
│
├── utils/
│   ├── config.py            # Configurações: URL da API, BD e caminhos
│   ├── validacao.py         # Validação dos dados de entrada
│   ├── extrair_dados.py     # Extração inicial: API para a base de dados
│   └── exporta_json.py      # Exportação dos dados para JSON
│
└── json/
    └── webstore.json        # Dados exportados (criado ao exportar)
```
 
## Base de dados
 
Os dados são guardados numa base de dados MySQL chamada `Webstore`, com 4 tabelas:
 
* `categorys`: guarda as categorias (`id_category`, `slug`, `name`).
* `brands`: guarda as marcas (`id_brand`, `name`).
* `products`: guarda os produtos (`id`, `title`, `description`, `price`) e liga à categoria (`id_category`) e à marca (`id_brand`, que pode ser vazio, porque alguns produtos não têm marca).
* `reviews`: guarda as avaliações (`id_review`, `rating`, `comment`, `data`, `name_reviewer`, `email_reviewer`) e liga ao produto (`id_product`). Ao remover um produto, as reviews dele são removidas automaticamente.
 
Na primeira execução, a opção "Extrair dados da API" carrega os produtos para a base de dados. Se a base de dados já tiver produtos, a extração não é repetida.
 
## Requisitos e configuração
 
É necessário ter o Python 3.10 ou superior e um servidor MySQL em funcionamento.
 
Instalar as dependências:
 
```
pip install -r requirements.txt
```
 
A ligação ao MySQL usa, por defeito, o host `localhost`, a porta `3306` e o utilizador `root`. A password é lida da variável de ambiente `DB_PASSWORD`:
 
```
# Windows (PowerShell)
$env:DB_PASSWORD="a_tua_password"
 
# Mac / Linux
export DB_PASSWORD="a_tua_password"
```
 
Se necessário, também é possível definir `DB_HOST`, `DB_PORT` e `DB_USER`.
 
## Execução da aplicação
 
Para executar a aplicação, basta correr o ficheiro principal a partir da pasta do projeto:
 
```
python3 main.py
```
 
👩‍💻
Samiris Santos — [LinkedIn](https://www.linkedin.com/in/samiris-santos/)
Linguagens de Scripting e Linha de Comandos | Análise de Dados | CEASE Digital
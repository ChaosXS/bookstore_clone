# Bookstore API

![Python](https://img.shields.io/badge/Python-7C3AED?style=for-the-badge&logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-7C3AED?style=for-the-badge&logo=django&logoColor=white) ![REST API](https://img.shields.io/badge/REST%20API-7C3AED?style=for-the-badge) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-7C3AED?style=for-the-badge&logo=postgresql&logoColor=white)


API REST de uma livraria, desenvolvida em Python com Django e Django REST Framework. O projeto reúne um catálogo de livros, produtos e categorias, além de módulos para pedidos.

## Tecnologias
- Python, Django 5.1 e Django REST Framework
- PostgreSQL e dj-database-url
- Docker Compose e arquivos de configuração para implantação

## Recursos implementados
| Recurso | Rota |
| --- | --- |
| Livros | `/api/v1/book/` |
| Autores | `/api/v1/author/` |
| Produtos | `/api/v1/product/` |
| Categorias | `/api/v1/category/` |
| Pedidos | `/api/v1/order/` |
| Administração | `/admin/` |

Os recursos usam viewsets e serializers; o recurso de livros exige autenticação no código atual.

## Executar localmente
1. Clone o repositório: `git clone https://github.com/ChaosXS/bookstore_clone.git`.
2. Entre na pasta `bookstore_clone` e crie um ambiente virtual Python.
3. Instale as dependências: `pip install -r requirements.txt`.
4. Configure um banco PostgreSQL de desenvolvimento e a variável de ambiente `DATABASE_URL`.
5. Execute `python manage.py migrate` e `python manage.py runserver`.
6. Abra `http://127.0.0.1:8000/api/v1/`.

## Estrutura
- `book/`: livros e autores.
- `product/`: produtos e categorias.
- `order/`: pedidos.
- `bookstore/`: configuração e rotas do Django.

Projeto de estudo. O fluxo de instalação deve ser validado no ambiente local; antes de publicar, revise a configuração de segurança e credenciais de desenvolvimento. O arquivo Compose referencia um build local, mas não há Dockerfile na raiz atualmente.

## Permissões e testes
A consulta do catálogo é pública; escrita de categorias e produtos requer usuário da equipe (staff). Pedidos exigem autenticação: clientes acessam somente seus próprios pedidos, e o servidor define o proprietário. Para criar um pedido, envie {"product_ids": [1, 2]} (IDs de produtos ativos; resposta contém a representação de product). Execute python manage.py test order product com um banco de teste. Use configurações de produção e revise as permissões antes de expor o serviço.

## Revisão local — 22/12/2026
Seis testes de regressão de acesso e criação de pedidos/catálogo passaram no Django com banco SQLite descartável.

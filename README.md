# Guia Turístico de Lisboa — Flask + SQLite

Trabalho de Sistemas de Informação (12E2) — Módulo 7, Acesso Remoto a Base de Dados.

## Correr no computador
```
pip install -r requirements.txt
python run.py
```
Abrir http://127.0.0.1:5000

## Páginas
- `/` Início
- `/locais` Locais a Visitar (tabela vinda da base de dados)
- `/gastronomia` Gastronomia Típica (com o Guia de Restaurantes da base de dados)
- `/restaurantes` Adicionar, editar e apagar restaurantes
- `/gerir_locais` Adicionar, editar e apagar locais

## Vercel
O ficheiro `api/index.py` e o `vercel.json` servem para pôr o site online no Vercel.
No Vercel a base de dados fica em `/tmp`, por isso as alterações feitas no site
online voltam aos dados iniciais quando o servidor reinicia.

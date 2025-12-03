import psycopg2

# Faz a conexão com banco de dados :)
def conectar():
    con = psycopg2.connect(
        dbname= 'velaflor',
        user='postgres',
        password='1234',
        host='localhost',
        port=5174
    )
    return con
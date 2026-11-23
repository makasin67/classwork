import sqlite3

# Подключаемся
con = sqlite3.connect("db/films_db.sqlite")
cur = con.cursor()

# Выполняем SELECT — commit() не нужен (мы ничего не меняли)
result = cur.execute("SELECT * FROM films LIMIT 5").fetchall()
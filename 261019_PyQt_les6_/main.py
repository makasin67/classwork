import sqlite3

con = sqlite3.connect("db/films_db.sqlite")
cur = con.cursor()

result = cur.execute("""SELECT title FROM films WHERE year >= 1997 AND 
       (genre = 9 OR genre = 7);""").fetchall()

for elem in result:
    print(*elem)

con.close()
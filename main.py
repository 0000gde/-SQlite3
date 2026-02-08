import sqlite3 

#cоздание базы
db = sqlite3.connect('my_first_database.db')


#cоздал курсор для работы
c = db.cursor()

#создаем нашу таблицу как базу данных

# c.execute(''' CREATE TABLE articles(
#           title text,
#           full_text text,
#           views integer,
#           avtor text
# )''')

# добавляем данные, 
# но второй раз таблицу не надо создовать и ее документируем

# c.execute('INSERT  INTO articles VALUES("Google is cool", "Google is realy", 100, "Admin") ')
# c.execute('INSERT  INTO articles VALUES("Facebook is cool", "Facebook is realy", 40, "Modest") ')
# c.execute('INSERT  INTO articles VALUES("Amazon is cool", "Amazon is really cool", 400, "Modest") ')

# Удаление данных
# c.execute('DELETE FROM articles WHERE avtor  = "Admin" ')

# Изменение данных
# c.execute("UPDATE articles SET avtor  = 'Admin'  WHERE title = 'Amazon is cool' ")

# выборка данных
# c.execute('SELECT rowid, * FROM articles WHERE rowid < 5 ORDER BY rowid DESC')
# items = c.fetchall()
# # print(c.fetchall())
# # print(c.fetchmany(2))
# # print(c.fetchone()[1])

# #вывод данных
# for el in items:
#     print(el[1] + '\n'+ el [4]) 


db.commit()
db.close()
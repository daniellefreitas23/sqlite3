import sqlite3

conn = sqlite3.connect('usuarios.db')
cursor = conn.cursor()

user = input("nome de usuario: ")
email = input("email: ")

cursor.execute('''
    INSERT INTO usuarios(nome, email) \
    VALUES (?, ?)
''', (user, email))

conn.commit()
conn.close()
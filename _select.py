import sqlite3

connection = sqlite3.connect("db.sqlite3")

cursor = connection.cursor()

command ="SELECT * FROM Users WHERE login = ? AND password = ?"
data = (login, password)


cursor.execute(command, data)

user = cursor.fetchone()

connection.close()

if user:
    return redirect('/')

return "Invalid login"


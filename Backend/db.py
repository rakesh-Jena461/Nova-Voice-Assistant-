import csv
import sqlite3

conn = sqlite3.connect("jarvis.db")
cursor = conn.cursor()

query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
cursor.execute(query)


query = "INSERT INTO sys_command VALUES (null,'idea intellij', 'C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\JetBrains')"
cursor.execute(query)
conn.commit()


query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
cursor.execute(query)

query = "INSERT INTO web_command VALUES (null,'google ', 'https://www.google.com/')"
cursor.execute(query)
conn.commit()

# query = "SELECT * FROM web_command WHERE name IN ('whatsapp')"
# cursor.execute(query)
# results = cursor.fetchall() 


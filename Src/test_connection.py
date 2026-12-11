from database import Database

db = Database()

db.cursor.execute("SHOW TABLES")

print(db.cursor.fetchall())

db.close()
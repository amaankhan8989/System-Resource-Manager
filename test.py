from database.database import Database

db = Database()

for row in db.get_all_metrics():
    print(row)

db.close()
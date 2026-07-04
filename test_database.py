from core.database import DatabaseManager

db = DatabaseManager()
db.initialize()

projects = db.get_projects()

for project in projects:
    print(project)

db.close()
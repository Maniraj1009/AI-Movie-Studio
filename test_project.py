from core.database import DatabaseManager
from core.project_manager import ProjectManager

db = DatabaseManager()
db.initialize()

pm = ProjectManager(db)

if pm.create_project("My First Project"):
    print("Project created successfully!")
else:
    print("Project creation failed!")

db.close()
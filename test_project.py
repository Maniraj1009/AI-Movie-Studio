from core.database import DatabaseManager
from core.project_manager import ProjectManager


db = DatabaseManager()
db.initialize()

pm = ProjectManager(db)

success, message = pm.create_project(
    "Earth Stops Spinning"
)

print(success)
print(message)

db.close()
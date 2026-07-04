from core.workspace import WorkspaceManager

workspace = WorkspaceManager()

workspace.open_project("Earth Stops Spinning")

print(workspace.current_project)
print(workspace.current_project_path)

workspace.select_image(
    workspace.current_project_path /
    "assets/images/image1.png"
)

print(workspace.current_image)
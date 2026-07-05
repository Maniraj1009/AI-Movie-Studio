# AI Movie Studio Handoff

Use this file as context for continuing development in ChatGPT.

## Project

AI Movie Studio is a Python 3.12+ PySide6 desktop app for creating AI-powered movies.

Workflow:

Idea -> Script -> Scene Planner -> Prompt Builder -> AI Image Generation -> Timeline -> Voice -> Music -> Render -> Movie

## Architecture Rules

- GUI must not access the database directly.
- Panels are views and emit signals.
- Panels must not communicate directly with other panels.
- Controllers coordinate GUI and core services.
- Controllers must not create widgets.
- Core contains business logic and filesystem/database managers.
- Keep every sprint runnable.
- Keep changes focused.
- Use type hints and docstrings.

Layer flow:

GUI -> Controllers -> Core -> Database / Filesystem

## Sprint 1 Completed

Sprint 1 implemented the first usable workspace features:

- Project browser refresh after project creation.
- New Project dialog wired through `MainWindow` and `WorkspaceController`.
- Asset browser import, refresh, delete, and selected-image state.
- Preview panel clearing for empty/deleted selections.
- Properties panel metadata display for selected assets.
- Status bar updates for current project, image count, and selected asset.
- Direct script test for `AssetManager.delete_image`.

## Recent Commits

- `0dbe8de feat(projects): wire new project creation`
- `0a75b67 feat(assets): add browser import and delete actions`
- `295a702 feat(properties): show selected asset metadata`

## Important Files

- `main.py`: app entry point.
- `app/application_context.py`: creates shared services.
- `gui/main_window.py`: owns menus, toolbar, docks, and GUI dialogs.
- `gui/controllers/workspace_controller.py`: coordinates project and asset panels with core managers.
- `gui/panels/project_panel.py`: project list panel.
- `gui/panels/asset_panel.py`: image asset browser panel.
- `gui/panels/preview_panel.py`: selected image preview panel.
- `gui/panels/properties_panel.py`: selected asset metadata panel.
- `gui/panels/timeline_panel.py`: timeline placeholder, still uncommitted at handoff time.
- `core/project_manager.py`: project creation and validation.
- `core/asset_manager.py`: image import/list/delete logic.
- `core/image_service.py`: image metadata extraction.
- `core/database.py`: SQLite database manager.
- `test_asset_manager.py`: asset deletion script test.
- `test_project.py`, `test_import.py`, `test_database.py`: existing script tests.

## Verification Run

The following passed after Sprint 1:

```powershell
.\.venv\Scripts\python.exe test_asset_manager.py
.\.venv\Scripts\python.exe test_database.py
.\.venv\Scripts\python.exe test_import.py
.\.venv\Scripts\python.exe test_project.py
.\.venv\Scripts\python.exe -c "from gui.main_window import MainWindow; from gui.controllers.workspace_controller import WorkspaceController; print('GUI imports passed.')"
```

Note: `pytest` is not installed in the local virtualenv, so the repo currently uses script-style tests.

## Current Git State At Handoff

Committed Sprint 1 work is clean, but these unrelated/uncommitted files remain:

```text
 M gui/panels/timeline_panel.py
?? AGENTS.md
?? ARCHITECTURE.md
?? CHANGELOG.md
?? ROADMAP.md
?? ai/
```

Do not revert these unless explicitly requested. Treat them as user/workspace changes.

## Recommended Next Sprint

Implement Sprint 2: Timeline foundation.

Suggested scope:

- Create a core scene model.
- Add timeline clip/scene widgets.
- Let selected assets be added to the timeline.
- Store scene duration.
- Keep panels decoupled through controller signals.
- Add focused script tests for scene/timeline business logic.

## Prompt To Continue

Copy/paste this into ChatGPT with the repository uploaded:

```text
You are continuing work on AI Movie Studio.

Read AGENTS.md and CHATGPT_HANDOFF.md first.
Analyze the codebase before making changes.
Preserve the architecture:
GUI -> Controllers -> Core -> Database / Filesystem.
Panels are views only and emit signals.
Controllers coordinate and must not create widgets.
Core owns business logic.

Implement Sprint 2: Timeline foundation.

Goals:
- Add a core scene model.
- Add timeline support for scene/clip entries.
- Allow selected image assets to be added to the timeline through controller coordination.
- Track scene duration.
- Keep the app runnable.
- Run tests after every change.
- Explain every modified file.
- Commit each completed feature using the format `feat(scope): description`.

Important: Do not revert existing uncommitted user changes unless explicitly asked.
```

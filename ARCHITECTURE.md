# AI Movie Studio Architecture

## Vision

AI Movie Studio is a desktop application for creating AI-generated movies from an idea.

Workflow:

Idea
→ Script
→ Scene Planner
→ Prompt Generator
→ AI Image Generation
→ Timeline
→ Animation
→ Audio
→ Render
→ Movie

---

# Layer Architecture

AI Movie Studio follows a layered architecture.

GUI
↓

Controllers
↓

Core Services
↓

Database / Filesystem

No layer may skip another layer.

Example:

GUI → Controller → Core

Never:

GUI → Database

---

# Folder Structure

app/
Application startup

core/
Business logic

gui/
User Interface

ai/
AI Providers

resources/
Icons, themes, fonts

projects/
User projects

docs/
Documentation

tests/
Unit tests

---

# GUI

MainWindow

Contains only:

- Menu
- Toolbar
- Status Bar
- Editor Workspace

No business logic.

---

# Editor Workspace

Contains:

- Project Panel
- Asset Panel
- Preview Panel
- Timeline Panel
- Properties Panel

---

# Controllers

Controllers coordinate the application.

Example:

WorkspaceController

Responsibilities:

- Load projects
- Load images
- Update preview
- Update properties
- Update status bar

Controllers never create widgets.

Controllers never access the database directly.

---

# Panels

Panels contain widgets.

Panels never communicate directly.

Panels emit signals.

---

# Widgets

Widgets display information.

Widgets never contain application logic.

---

# Core

Core contains:

ProjectManager

AssetManager

WorkspaceManager

ImageService

Database

Core never imports GUI.

---

# AI

Future providers:

- Hugging Face
- ComfyUI
- OpenAI
- Local Stable Diffusion

All providers implement the same interface.

---

# Coding Standards

One class per file.

One responsibility per class.

Public methods first.

Private helpers last.

Type hints required.

Docstrings required.

Signals instead of tight coupling.

No duplicated code.
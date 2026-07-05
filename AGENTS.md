# AI Movie Studio - AI Coding Agent Instructions

## Project Vision

AI Movie Studio is a desktop application for creating AI-powered movies.

Workflow

Idea
→ Script
→ Scene Planner
→ Prompt Builder
→ AI Image Generation
→ Timeline
→ Voice
→ Music
→ Render
→ Movie

------------------------------------------------------------

# Tech Stack

Python 3.12+

PySide6

SQLite

FFmpeg

MVC-inspired Architecture

Git

------------------------------------------------------------

# Architecture

Business Logic

↓

Controllers

↓

Core

↓

Database

GUI

↓

Controllers

↓

Core

Never

GUI → Database

Never

Panels → Panels

Always

Panels → Controller

Controller → Core

------------------------------------------------------------

# Folder Responsibilities

app/

Application startup.

core/

Business logic.

Managers.

Database.

Image processing.

gui/

Qt UI.

Panels.

Widgets.

Dialogs.

Controllers.

ai/

AI providers.

Prompt generation.

Job queue.

resources/

Icons.

Themes.

Fonts.

projects/

User projects.

------------------------------------------------------------

# Coding Standards

One class per file.

One responsibility per class.

Use type hints.

Use docstrings.

Avoid duplicate code.

Keep methods small.

Follow Qt Signals/Slots.

------------------------------------------------------------

# Controllers

Controllers coordinate the application.

They may

Load projects

Load assets

Update preview

Update properties

Update status bar

Controllers never create widgets.

Controllers never access the database directly.

------------------------------------------------------------

# Panels

Panels are views.

Panels emit signals.

Panels never communicate directly.

------------------------------------------------------------

# Widgets

Widgets display data only.

Widgets should not contain business logic.

------------------------------------------------------------

# Core

Core is stable.

Reuse existing managers.

Avoid modifying core unless necessary.

------------------------------------------------------------

# AI

Every provider must implement the same interface.

Future providers

Hugging Face

OpenAI

ComfyUI

Local Stable Diffusion

Replicate

------------------------------------------------------------

# Development Rules

Do not redesign architecture.

Do not rename folders.

Do not replace existing managers.

Keep commits focused.

Every sprint must leave the application runnable.

------------------------------------------------------------

# Code Quality

PEP8

Type hints

Docstrings

Meaningful names

No unused imports

No placeholder implementations in release code.

------------------------------------------------------------

# Git Commit Format

feat(scope): description

fix(scope): description

refactor(scope): description

docs(scope): description

test(scope): description

------------------------------------------------------------

Always preserve architecture consistency.
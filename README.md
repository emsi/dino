# Dino Project

## Description
Dino Project is a step-by-step tutorial implementation of a classic endless runner game inspired by the offline Chrome dinosaur game. The project demonstrates how to build a game using **Entity Component System (ECS)** architecture with the **esper** library and **pygame**.

## Project Status: Step 01 - Menu Scene

This repository contains a progressive implementation of the game, with each step teaching different aspects of ECS architecture:
- **Step 01 (Current)**: Menu scene with title, navigation, and basic rendering
- Future steps will add gameplay mechanics, collision detection, scoring, and more

**Current Features:**
- Main menu with START GAME and QUIT options
- Menu navigation using arrow keys
- Clean ECS architecture with esper
- Visual effects: selection highlighting, title shadow

## Architecture

The project uses **Entity Component System (ECS)** design pattern via the [esper](https://github.com/benmoran56/esper) library:

```
dino/
├── components/          # ECS Components (data containers)
│   ├── transform.py     # Position
│   ├── renderable.py    # Sprite, Text
│   └── menu.py          # MenuItem, Selected
├── processors/          # ECS Processors/Systems (logic)
│   ├── rendering.py     # RenderingProcessor
│   └── input.py         # MenuInputProcessor
├── scenes/              # Game scenes (world contexts)
│   ├── base.py          # BaseScene (abstract)
│   └── menu.py          # MenuScene
├── constants.py         # Game constants
└── resources.py         # Asset loading/caching
```

### ECS Concepts in This Project

- **Entities**: Game objects (menu items, sprites) represented as integer IDs
- **Components**: Pure data classes (Position, Text, Sprite, MenuItem)
- **Processors**: Systems that operate on entities with specific component combinations
- **World**: esper context that manages entities, components, and processors

## Installation

### Prerequisites
- **uv** package manager (`curl -LsSf https://astral.sh/uv/install.sh | sh`)

### Clone the repository:
```bash
git clone https://github.com/your-username/dino-project.git
cd dino-project
```

### Install using uv (Recommended)
This repository provides `pyproject.toml` and `uv.lock`:
```bash
uv sync           # installs dependencies from uv.lock / pyproject.toml
uv run main.py
```

## Usage

Run the main script to start the game:
```bash
uv run main.py
```

### Controls (Step 01 - Menu):
- **UP/DOWN arrows**: Navigate menu
- **ENTER**: Select menu item
- **ESC** or close window: Quit


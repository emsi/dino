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
- **Python 3.13** or newer
- (Recommended) Create and activate a virtual environment before installing dependencies

### Clone the repository:
```bash
git clone https://github.com/your-username/dino-project.git
cd dino-project
```

### Option A — Install using uv (Recommended)
This repository provides `pyproject.toml` and `uv.lock`:
```bash
uv sync           # installs dependencies from uv.lock / pyproject.toml
uv run main.py
```
To add or remove packages with uv:
```bash
uv add <package>     # add a dependency
uv remove <package>  # remove a dependency
```

### Option B — Install using pip
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install --upgrade pip
pip install esper pygame pillow
```

## Usage

Run the main script to start the game:
```bash
python main.py
# or with uv
uv run main.py
```

### Controls (Step 01 - Menu):
- **UP/DOWN arrows**: Navigate menu
- **ENTER**: Select menu item
- **ESC** or close window: Quit

## Dependencies

- **esper** (>=3.0.0) - Entity Component System library
- **pygame** (>=2.6.1) - Game development framework
- **pillow** (>=11.3.0) - Image loading and processing

## Development

See [CLAUDE.md](CLAUDE.md) for coding conventions and guidelines.

Key conventions:
- No magic numbers/strings (use constants)
- Python 3.13+ type hints
- Comprehensive docstrings
- Avoid nested loops when possible

## Tutorial Branches

Each step of the tutorial is on a separate branch:
- `esper/01` - Menu scene (current)
- `esper/02` - (Coming soon) Gameplay scene with player movement
- `esper/03` - (Coming soon) Obstacle spawning and collision detection
- And more...

## License

This is an educational project demonstrating ECS architecture with pygame and esper.

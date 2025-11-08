# Dino Project

## Description
Dino Project is a step-by-step tutorial implementation of a classic endless runner game inspired by the offline Chrome dinosaur game. The project demonstrates how to build a game using **Entity Component System (ECS)** architecture with the **esper** library and **pygame**.

## Project Status: Step 02 - Gameplay Scene

This repository contains a progressive implementation of the game, with each step teaching different aspects of ECS architecture:
- **Step 01**: Menu scene with title, navigation, and basic rendering
- **Step 02 (Current)**: Gameplay scene with player, obstacles, physics, and collision detection
- Future steps will add scoring, difficulty scaling, and additional features

**Current Features:**
- Main menu with START GAME and QUIT options
- Gameplay scene with jumping dino and scrolling obstacles
- Physics system with gravity and jump mechanics
- Forgiving hitbox collision detection (per-side shrinking)
- Infinite scrolling floor
- Random cactus spawning
- Game over state with restart functionality
- Clean ECS architecture with esper world contexts

## Architecture

The project uses **Entity Component System (ECS)** design pattern via the [esper](https://github.com/benmoran56/esper) library:

```
dino/
├── components/          # ECS Components (data containers)
│   ├── transform.py     # Position
│   ├── renderable.py    # Sprite, Text
│   ├── menu.py          # MenuItem, Selected
│   ├── physics.py       # Velocity, Gravity, Hitbox
│   └── gameplay.py      # Player, Obstacle, ScrollingObject, GameOver
├── processors/          # ECS Processors/Systems (logic)
│   ├── rendering.py     # RenderingProcessor
│   ├── input.py         # MenuInputProcessor
│   ├── physics.py       # MovementProcessor, GravityProcessor
│   └── gameplay.py      # PlayerInputProcessor, ScrollingProcessor, SpawnProcessor, etc.
├── scenes/              # Game scenes (world contexts)
│   ├── base.py          # BaseScene (abstract)
│   ├── menu.py          # MenuScene
│   └── gameplay.py      # GameplayScene
├── constants.py         # Game constants
└── resources.py         # Asset loading/caching
```

### ECS Concepts in This Project

- **Entities**: Game objects (player, cacti, floor tiles, menu items) represented as integer IDs
- **Components**: Pure data classes (Position, Velocity, Sprite, Hitbox, Player, Obstacle)
- **Processors**: Systems that operate on entities with specific component combinations (physics, collision, rendering)
- **World Contexts**: esper worlds for scene isolation (menu world, gameplay world)

### Key Features Demonstrated

**Step 02 Highlights:**
- **Forgiving Hitboxes**: Per-side shrinking for fair collision detection
  - Dino: 5px shrink on all sides
  - Cactus: Asymmetric shrinking (3px left, 2px right, 3px top, 0px bottom)
- **Physics System**: Gravity processor with proper jump mechanics
- **World Management**: Clean scene transitions by deleting/recreating worlds
- **Infinite Scrolling**: Floor tiles repositioned rather than deleted for memory efficiency
- **Processor Priorities**: Careful ordering ensures correct game logic flow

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

### Controls

**Menu Scene:**
- **UP/DOWN arrows**: Navigate menu
- **ENTER**: Select menu item
- **ESC** or close window: Quit

**Gameplay Scene:**
- **SPACE**: Jump
- **Any key** (when game over): Return to menu
- **ESC** or close window: Quit


# Dino Project

## Description
Dino Project is a classic endless runner game inspired by the offline Chrome dinosaur game.
Control the dinosaur, avoid obstacles, and challenge your reflexes as the game speed increases.
It’s built with Python and Pygame to provide a fun and engaging experience.

## Installation

Prerequisites
- Python 3.8 or newer installed
- (Recommended) Create and activate a virtual environment before installing dependencies

Clone the repository:
```
git clone https://github.com/your-username/dino-project.git
cd dino-project
```

Option A — Install using uv (this repository provides pyproject.toml and uv.lock)
```
uv install           # installs dependencies from uv.lock / pyproject.toml
uv run python main.py
```
To add or remove packages with uv:
```
uv add pygame        # add a dependency
uv remove <package>  # remove a dependency
```

Option B — Install using pip
If you prefer pip or don't use uv, install pygame directly. If a requirements.txt exists use it; otherwise install pygame:
```
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install --upgrade pip
pip install pygame
# or, if a requirements.txt exists:
# pip install -r requirements.txt
```

Run the game
```
python main.py
```

If you use a different workflow, follow your project's manifest (pyproject.toml) or consult uv's documentation.

## Usage
Run the main script to start the game:
```
python main.py
```
Controls:
- Press SPACE to jump.
- Press Right Shift (RSHIFT) to shoot a bullet.

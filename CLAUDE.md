This project uses pygame and esper.  See @esper.md for esper documentation.

# PROJECT OVERVIEW

## Tech Stack & Tools
- **Game Framework**: pygame (display, input, rendering)
- **ECS Framework**: esper 3.0 (Entity Component System)
- **Image Loading**: PIL/Pillow (asset loading and conversion)
- **Python Version**: 3.12+
- **Package Manager**: uv

## Architecture Pattern: Entity Component System (ECS)

This project implements a classic Chrome dinosaur runner game using ECS architecture:

### Core ECS Concepts
1. **Entities**: Integer IDs representing game objects (player, obstacles, floor tiles, menu items)
2. **Components**: Pure data classes (Position, Velocity, Sprite, Hitbox, etc.)
3. **Processors**: Systems containing all game logic (physics, rendering, collision, etc.)
4. **World Contexts**: Isolated esper worlds for different scenes (menu, gameplay)

### Component Categories

**Transform Components** (dino/components/transform.py):
- `Position(x, y)`: 2D position component

**Renderable Components** (dino/components/renderable.py):
- `Sprite(surface)`: Pygame surface for sprite rendering
- `Text(content, font_size, color)`: Text rendering data

**Physics Components** (dino/components/physics.py):
- `Velocity(x, y)`: Movement velocity
- `Gravity(acceleration)`: Gravity effect marker
- `Hitbox(width, height, shrink_left, shrink_right, shrink_top, shrink_bottom)`: Per-side collision box with forgiving hitboxes

**Gameplay Components** (dino/components/gameplay.py):
- `Player()`: Tag for player entity
- `Obstacle()`: Tag for obstacle entities
- `ScrollingObject(speed)`: Horizontal scrolling behavior
- `GameOver()`: Tag for game over state

**Menu Components** (dino/components/menu.py):
- `MenuItem(text, action)`: Menu item with callback
- `Selected()`: Tag for currently selected menu item

### Processor Systems

**Rendering** (dino/processors/rendering.py):
- `RenderingProcessor`: Handles all visual rendering (sprites, text, backgrounds, game over overlay)

**Physics** (dino/processors/physics.py):
- `MovementProcessor`: Applies velocity to position
- `GravityProcessor`: Applies gravity and ground clamping

**Input** (dino/processors/input.py):
- `MenuInputProcessor`: Menu navigation with UP/DOWN/ENTER keys

**Gameplay** (dino/processors/gameplay.py):
- `PlayerInputProcessor`: Jump input handling (SPACE key)
- `ScrollingProcessor`: Scrolls floor and obstacles
- `SpawnProcessor`: Random cactus spawning at intervals
- `CleanupProcessor`: Removes off-screen entities
- `CollisionProcessor`: Forgiving hitbox collision detection
- `GameOverInputProcessor`: Returns to menu on any key press during game over

### Scene Architecture

**Base Scene** (dino/scenes/base.py):
- Abstract base class providing lifecycle methods:
  - `setup()`: Initialize scene
  - `run()`: Main game loop
  - `cleanup()`: Clean up resources
  - `handle_events()`: Process pygame events
  - `update()`: Update game logic

**Menu Scene** (dino/scenes/menu.py):
- Uses "menu" world context
- Entities: Title, menu items, dino sprite
- Processors: MenuInputProcessor, RenderingProcessor
- Transitions to GameplayScene when START GAME selected

**Gameplay Scene** (dino/scenes/gameplay.py):
- Uses "gameplay" world context (deleted/recreated on each run for clean state)
- Entities: Player, floor tiles (3 for seamless scrolling), dynamically spawned cacti
- Processors: 10 processors in priority order (higher = earlier)
- Returns to menu on game over

### Resource Management (dino/resources.py)

**Resources** class - Singleton-style resource manager:
- `load_sprite(path, width, height)`: Load and cache sprites using PIL → pygame conversion
- `get_font(size)`: Load and cache fonts
- `load_all_sprites()`: Preload all game sprites
- Convenience methods: `get_dino_sprite()`, `get_floor_sprite()`, `get_cactus_sprite()`

**Caching Strategy**:
- Sprites cached by path + dimensions
- Fonts cached by size
- Prevents redundant loading during gameplay

### Constants Management (dino/constants.py)

All magic numbers/strings defined as `Final` type-hinted constants:
- Screen dimensions and colors
- Physics constants (gravity, jump velocity, ground position)
- Asset paths
- Forgiving hitbox shrinking values (per-side configuration)
- Menu layout values
- Game over text and positioning

### Key Design Patterns

1. **World Context Isolation**: Separate esper worlds for menu vs gameplay prevent processor/entity conflicts
2. **Forgiving Hitboxes**: Per-side shrinking (5px dino, 3/2/3/0px cactus) for fair gameplay
3. **Infinite Scrolling**: Floor tiles repositioned (not deleted) for memory efficiency
4. **Processor Priorities**: Careful ordering ensures correct logic flow (input → physics → collision → rendering)
5. **Tag Components**: Empty dataclasses (`Player`, `Obstacle`, `Selected`, `GameOver`) used as markers
6. **Scene Lifecycle**: Clean setup/run/cleanup pattern via BaseScene abstract class

### Game Flow

1. **Startup** (main.py):
   - Initialize pygame
   - Create display and clock
   - Launch MenuScene

2. **Menu Scene**:
   - Switch to "menu" world
   - Create title, dino sprite, menu items
   - Register menu processors
   - Wait for user selection

3. **Gameplay Scene**:
   - Delete old "gameplay" world if exists
   - Create fresh "gameplay" world
   - Spawn player and floor tiles
   - Register gameplay processors
   - Game loop: spawn cacti, scroll, check collisions
   - On collision: create GameOver entity, freeze game, show overlay
   - On any key: return to menu

4. **World Management**:
   - `esper.switch_world(name)`: Create or switch to world
   - `esper.delete_world(name)`: Clean up old world
   - `esper.list_worlds()`: Check existing worlds

### Asset Structure
```
assets/
├── dino.png       # Player sprite (45x50)
├── floor.png      # Floor tile (1200x13)
├── cac.png        # Cactus obstacle (20x40)
└── bullet.jfif    # (Not currently used)
```

### Processor Priority Order (Gameplay)
```
Priority 10: GameOverInputProcessor  (check for return to menu)
Priority 9:  PlayerInputProcessor    (handle jump input)
Priority 8:  GravityProcessor        (apply gravity)
Priority 7:  MovementProcessor       (apply velocity to position)
Priority 6:  ScrollingProcessor      (scroll floor/obstacles)
Priority 5:  SpawnProcessor          (spawn new cacti)
Priority 4:  CollisionProcessor      (detect collisions)
Priority 3:  CleanupProcessor        (remove off-screen entities)
Priority 1:  RenderingProcessor      (draw everything)
```

# CODING CONVENTIONS

* Make sure to write documentation for each method/function. Make sure to update the documentation if the function signature changes.
* Simple, one-time obvious helper functions can be prefixed with _ and left without documentation.

* Write short, optimized code rather than lengthy verbose spaghetti.
* Generate functional and vectorized code whenever possible avoiding loops.
* Do not create nested loops in your code unless absolutely necessary!

* Use python 3.12+ typing hints whenever possible.
* Avoid duplicated code!

* Do not use magic numbers or strings. Define them as constants first in dino/constants.py.

* Use dataclass decorator for all Component classes following esper conventions.

# ECS Development Guidelines

* **Components**: Pure data only, no logic. Use `@dataclass` decorator.
* **Processors**: All game logic goes here. Inherit from `esper.Processor`.
* **Entity Creation**: Use `esper.create_entity()` then `esper.add_component()`.
* **Component Queries**: Use `esper.get_components(ComponentA, ComponentB)` for iteration.
* **World Contexts**: Always call `esper.switch_world(name)` before creating entities/processors.
* **Processor Priority**: Higher numbers run first. Use priorities to control execution order.

# Documentation
Output docstrings in the following format:
```
def function_name(arg1: arg1_type, arg2: arg2_type) -> return_type:
    """
    Description of the function.

    :param arg1: Description of the first argument.
    :param arg2: Description of the second argument.
    :return: Description of the return value.
    """
    ...
```

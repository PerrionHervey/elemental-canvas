# Elemental Canvas 🎨

Elemental Canvas is an interactive Python digital-art application built with Pygame Community Edition. Paint with animated particles inspired by **fire, water, earth, and air**, adjust your brush settings, customize colors, and save your work as a PNG image.

## Features

- Four distinct particle effects: rising fire embers, falling and splashing water, bouncing earth fragments, and swirling air
- Paint by clicking and dragging in the canvas
- Select elements using clickable buttons or the number keys
- Choose color swatches or apply a custom 6-digit HEX color
- Adjust brush size and particle density
- Clear the canvas or save artwork as PNG files

## Requirements

- Python 3 installed on your computer
- Pygame Community Edition (`pygame-ce`)

## Installation and running

1. Download or clone this repository and open its folder in VS Code.
2. Open the VS Code terminal in the project folder.
3. Install the dependency:

   ```powershell
   python -m pip install -r requirements.txt
   ```

   On Windows, use `py -m pip install -r requirements.txt` if `python` does not work.

4. Start the program:

   ```powershell
   python main.py
   ```

## Controls

| Control | Action |
| --- | --- |
| `1`, `2`, `3`, `4` | Select Fire, Water, Earth, or Air |
| Left-click and drag inside canvas | Paint particles |
| `[` / `]` | Decrease / increase brush size |
| `-` / `=` | Decrease / increase particle density |
| Click a color swatch | Choose a preset color |
| Click HEX box, type 6 digits, press Enter or Apply | Set a custom color (without `#`) |
| `C` | Clear the canvas |
| `S` | Save a PNG image |
| `Esc` | Exit (when the HEX field is not active) |

The toolbar also has clickable controls for the elements, brush size, density, Clear, and Save PNG.

## Saved artwork

Press **S** or click **Save PNG**. The application creates an `artwork/` folder next to `main.py` automatically, then saves an image named like `elemental_YYYYMMDD_HHMMSS_microseconds.png`. The saved image contains your canvas artwork, not the menus.

## How it works

The program uses a `Particle` class to store each particle's position, velocity, color, size, and remaining lifetime. Pygame updates and draws these particles each frame. Different conditionals and movement rules create different effects for the four elements. Particle trails are drawn onto a separate surface so they remain visible while the animation runs.

## Project files

```text
elemental-canvas/
├── main.py          # The application
├── README.md        # Setup, features, and controls
├── proposal.md      # Initial project proposal
├── requirements.txt # Python dependency
└── artwork/         # Created automatically after saving an image
```

## Course context

This is a Programming for Digital Arts final project demonstrating Python functions, classes, conditionals, loops, randomization, event handling, animation, and digital-art image export.

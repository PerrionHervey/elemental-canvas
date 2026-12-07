# Elemental Canvas: Interactive Particle Art

## Demo

**Demo Video:** [Watch my Elemental Canvas demonstration](PASTE-YOUR-VIDEO-URL-HERE)

> Replace `PASTE-YOUR-VIDEO-URL-HERE` with the link to your finished project video before submitting. Make sure your instructor can open the link.

## GitHub Repository

**GitHub Repo:** [Elemental Canvas on GitHub](https://github.com/YOUR-USERNAME/elemental-canvas)

> Replace `YOUR-USERNAME` with your actual GitHub username before submitting.

## Description

Elemental Canvas is an interactive digital art program that I created using Python and Pygame Community Edition. Users can draw with animated particles inspired by four natural elements: fire, water, earth, and air. Each element has its own appearance and motion. Fire rises like glowing embers, water falls and splashes, earth particles fall and bounce, and air particles swirl through the canvas. The goal of the project is to combine programming with digital art and give users a creative way to make elemental effects.

To use the application, users can select an element using the number keys or on-screen buttons, then click and drag the mouse across the canvas to create particles. The interface also includes color swatches, a field for entering a custom HEX color, brush-size controls, and particle-density controls. Users can clear their work or save the visible artwork as a PNG image. These features turn a simple particle animation into an interactive art-making tool.

I designed the program with a dark background so that the colored particles would be easier to see. I also separated the drawing area from the interface so that saved images do not include the menus or buttons. A particle class organizes details such as position, speed, color, size, and lifetime. By using loops, conditionals, random values, functions, and Pygame events, I made the elements behave differently while keeping the controls easy to use. This project helped me practice the programming and animation skills covered in my Programming for Digital Arts course.

## Project Files

- **`main.py`** — The main Python program. It creates the Pygame window, handles mouse and keyboard input, draws the interface, animates particles, and saves images.
- **`README.md`** — This document. It explains the project, its features, how to run it, and possible future improvements.
- **`proposal.md`** — My original final project proposal, including my goals, planned features, challenges, and milestones.
- **`requirements.txt`** — Lists the Python package needed to run the project (`pygame-ce`).
- **`artwork/`** — A folder the program creates when a user saves a PNG image. It contains exported artwork and may not appear until the first image is saved.

## Features and Controls

| Control | Action |
| --- | --- |
| `1`, `2`, `3`, `4` | Select Fire, Water, Earth, or Air |
| Left-click and drag on the canvas | Draw elemental particles |
| Click an element button | Select an element |
| Click a color swatch | Change the selected element's color |
| Enter six HEX digits and press Enter or Apply | Use a custom color (without `#`) |
| `[` and `]` | Decrease or increase brush size |
| `-` and `=` | Decrease or increase particle density |
| `C` | Clear the canvas |
| `S` | Save a PNG image to `artwork/` |
| `Esc` | Close the program when the HEX field is not active |

The interface also includes clickable brush, density, clear, and save buttons.

## How to Run the Project

1. Download or clone the GitHub repository onto a computer with Python 3 installed.
2. Open the `elemental-canvas` folder in Visual Studio Code.
3. Open the VS Code terminal and install the required package:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python main.py
   ```

5. Select an element and use the mouse to start drawing. Press `S` to export your artwork.

On Windows, the `py` command can be used in place of `python` if necessary.

## Design Considerations and Challenges

I wanted each element to be recognizable without using complicated images or 3D models, so I relied on shapes, color, and particle movement. I also needed to manage particle lifetimes so that too many moving particles would not slow down the application. Separating the art canvas from the interface helped keep the PNG export focused on the actual artwork. Another challenge was making several controls work together while keeping the program beginner-friendly.

## Future Improvements

In the future, I would like to add more particle effects, including lightning, ice, and combinations of different elements. I would also like to offer more brush shapes, an undo button, and the option to save short animations as GIF or video files. Additional improvements could include sound effects, background choices, and presets that let users create more detailed digital art.

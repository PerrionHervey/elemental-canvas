"""Elemental Canvas: fullscreen, clickable toolbar and custom colors.

Requires: python -m pip install pygame-ce
Run: python main.py

Choose an element, pick a swatch or enter a 6-character HEX color,
then paint in the canvas. Save PNG files with S or the Save button.
Press F11 to toggle fullscreen and Esc to quit.
"""

from datetime import datetime
from pathlib import Path
import math
import random

import pygame

pygame.init()

WIDTH, HEIGHT = 1000, 780
CANVAS_TOP = 220
GROUND = 615
CANVAS_HEIGHT = GROUND - CANVAS_TOP
BACKGROUND = (15, 15, 30)
PANEL = (23, 26, 44)
BUTTON = (42, 47, 70)
BORDER = (75, 82, 110)
WHITE = (245, 245, 250)
MUTED = (168, 177, 195)
GREEN = (145, 245, 165)

# Start in fullscreen. SCALED preserves the original 1000x780 layout,
# including correct mouse positions, on monitors of different resolutions.
fullscreen = True
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.FULLSCREEN)
pygame.display.set_caption("Elemental Canvas")
clock = pygame.time.Clock()

# Keep painting and animated particles separate from the interface.
paint_layer = pygame.Surface((WIDTH, CANVAS_HEIGHT))
paint_layer.fill(BACKGROUND)
canvas_view = pygame.Surface((WIDTH, CANVAS_HEIGHT))
glow_layer = pygame.Surface((WIDTH, CANVAS_HEIGHT), pygame.SRCALPHA)

ELEMENTS = {
    1: {"name": "Fire", "color": (255, 100, 35)},
    2: {"name": "Water", "color": (45, 160, 255)},
    3: {"name": "Earth", "color": (100, 185, 110)},
    4: {"name": "Air", "color": (190, 235, 255)},
}

# Suggested colors; every element can also have a completely custom HEX color.
PALETTES = {
    1: [(255, 100, 35), (255, 55, 65), (255, 195, 65),
        (245, 100, 160), (170, 110, 255)],
    2: [(45, 160, 255), (25, 210, 220), (90, 100, 255),
        (135, 220, 255), (40, 220, 150)],
    3: [(100, 185, 110), (145, 122, 80), (200, 165, 100),
        (120, 225, 140), (145, 145, 195)],
    4: [(190, 235, 255), (125, 195, 255), (220, 190, 255),
        (235, 235, 245), (160, 250, 210)],
}

selected_element = 1
brush_size = 3      # 1-6
particle_density = 5  # 1-12
particles = []
hex_text = "FF6423"
hex_focused = False
status_text = "Click an element, choose a color, then drag in the canvas."
status_until = pygame.time.get_ticks() + 6500

font_title = pygame.font.SysFont("arial", 36, bold=True)
font_button = pygame.font.SysFont("arial", 21, bold=True)
font_medium = pygame.font.SysFont("arial", 19)
font_small = pygame.font.SysFont("arial", 16)

# Clickable areas of the interface.
element_buttons = {
    number: pygame.Rect(27 + (number - 1) * 244, 91, 214, 53)
    for number in ELEMENTS
}
swatch_rects = [pygame.Rect(115 + i * 44, 160, 32, 32) for i in range(5)]
hex_input_rect = pygame.Rect(510, 158, 132, 37)
apply_rect = pygame.Rect(651, 158, 97, 37)
brush_minus = pygame.Rect(187, 642, 38, 38)
brush_plus = pygame.Rect(271, 642, 38, 38)
density_minus = pygame.Rect(481, 642, 38, 38)
density_plus = pygame.Rect(565, 642, 38, 38)
clear_rect = pygame.Rect(744, 638, 95, 44)
save_rect = pygame.Rect(852, 638, 121, 44)


def rgb_to_hex(color):
    return "{:02X}{:02X}{:02X}".format(*color)


def mix_colors(a, b, amount):
    return tuple(int(c1 * (1 - amount) + c2 * amount)
                 for c1, c2 in zip(a, b))


def show_status(message, seconds=3):
    global status_text, status_until
    status_text = message
    status_until = pygame.time.get_ticks() + seconds * 1000


def select_element(number):
    global selected_element, hex_text, hex_focused
    selected_element = number
    hex_text = rgb_to_hex(ELEMENTS[number]["color"])
    hex_focused = False


def set_color(color):
    global hex_text
    ELEMENTS[selected_element]["color"] = color
    hex_text = rgb_to_hex(color)
    show_status(f"{ELEMENTS[selected_element]['name']} color: #{hex_text}")


def apply_hex_color():
    global hex_focused
    if len(hex_text) != 6:
        show_status("Enter exactly 6 HEX digits, e.g. 33AAFF", 4)
        return
    try:
        color = tuple(int(hex_text[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        show_status("HEX colors use only 0-9 and A-F.", 4)
        return
    set_color(color)
    hex_focused = False


class Particle:
    def __init__(self, x, y, element, brush, color, splash=False):
        self.x = float(x)
        self.y = float(y)
        self.element = element
        self.base_color = color
        self.splash = splash
        self.size = random.randint(2, 5) + brush // 2
        self.life = random.randint(35, 70)
        self.phase = random.uniform(0, math.tau)
        self.color = color

        if element == 1:  # Fire: glowing embers that rise
            self.vx = random.uniform(-1.6, 1.6)
            self.vy = random.uniform(-4.5, -2.0)
            self.color = random.choice([
                mix_colors(color, WHITE, 0.3),
                color,
                mix_colors(color, BACKGROUND, 0.25),
            ])
        elif element == 2:  # Water: droplets, gravity, splash
            self.vx = random.uniform(-2.8, 2.8)
            self.vy = (random.uniform(-5, -2) if splash
                       else random.uniform(-2, 1))
            if splash:
                self.life = random.randint(14, 25)
                self.size = random.randint(2, 4)
        elif element == 3:  # Earth: rock-shaped fragments
            self.vx = random.uniform(-2.0, 2.0)
            self.vy = random.uniform(-3.5, -0.5)
            self.color = random.choice([
                color,
                mix_colors(color, (195, 165, 110), 0.3),
                mix_colors(color, BACKGROUND, 0.25),
            ])
        else:  # Air: wavy movement
            self.vx = random.uniform(-2.2, 2.2)
            self.vy = random.uniform(-1.7, 0.3)
            self.life = random.randint(60, 100)

    def update(self):
        self.life -= 1
        new_particles = []
        if self.element == 1:
            self.x += self.vx + math.sin(self.phase) * 0.6
            self.y += self.vy
            self.phase += 0.2
        elif self.element == 2:
            self.vy += 0.18
            self.x += self.vx
            self.y += self.vy
            if self.y >= GROUND and self.vy > 0:
                self.life = 0
                if not self.splash:
                    new_particles = [
                        Particle(self.x, GROUND - 1, 2, brush_size,
                                 self.base_color, splash=True)
                        for _ in range(4)
                    ]
        elif self.element == 3:
            self.vy += 0.16
            self.x += self.vx
            self.y += self.vy
            if self.y >= GROUND - 1:
                self.y = GROUND - 1
                self.vy *= -0.45
                self.vx *= 0.8
        else:
            self.phase += 0.18
            self.x += self.vx + math.cos(self.phase) * 1.5
            self.y += self.vy + math.sin(self.phase) * 1.2
        return new_particles

    def paint_trail(self, surface):
        if not (0 <= self.x < WIDTH and CANVAS_TOP <= self.y < GROUND):
            return
        color = mix_colors(self.color, BACKGROUND, 0.5)
        pos = (int(self.x), int(self.y - CANVAS_TOP))
        pygame.draw.circle(surface, color, pos, max(1, self.size // 2))

    def draw_glow(self, surface):
        if self.element == 1:
            alpha = min(90, max(0, self.life * 2))
            glow = (*self.base_color, alpha)
            pygame.draw.circle(surface, glow,
                               (int(self.x), int(self.y - CANVAS_TOP)),
                               self.size * 4)

    def draw(self, surface):
        x, y = int(self.x), int(self.y - CANVAS_TOP)
        if self.element == 3:
            s = self.size
            pygame.draw.polygon(surface, self.color, [
                (x - s, y - s), (x + s, y - s // 2),
                (x + s, y + s), (x - s // 2, y + s)
            ])
        elif self.element == 4:
            pygame.draw.line(surface, self.color, (x, y), (x - 8, y + 3), 2)
            pygame.draw.circle(surface, self.color, (x, y), 2)
        else:
            pygame.draw.circle(surface, self.color, (x, y), self.size)


def create_particles(x, y):
    spread = (brush_size - 1) * 5
    color = ELEMENTS[selected_element]["color"]
    for _ in range(particle_density):
        px = x + random.uniform(-spread, spread)
        py = y + random.uniform(-spread, spread)
        particles.append(Particle(px, py, selected_element, brush_size, color))


def save_artwork(image):
    output_dir = Path(__file__).resolve().parent / "artwork"
    output_dir.mkdir(exist_ok=True)
    filename = "elemental_" + datetime.now().strftime("%Y%m%d_%H%M%S_%f") + ".png"
    output_path = output_dir / filename
    pygame.image.save(image, str(output_path))
    return output_path


def clear_artwork():
    particles.clear()
    paint_layer.fill(BACKGROUND)
    show_status("Canvas cleared")


def draw_button(rect, label, active=False, accent=None):
    fill = (36, 42, 62) if not active else (50, 56, 80)
    pygame.draw.rect(screen, fill, rect, border_radius=9)
    pygame.draw.rect(screen, accent if active and accent else BORDER,
                     rect, 2 if active else 1, border_radius=9)
    label_color = accent if active and accent else WHITE
    label_surface = font_button.render(label, True, label_color)
    screen.blit(label_surface, label_surface.get_rect(center=rect.center))


def draw_interface():
    screen.fill(BACKGROUND)
    pygame.draw.rect(screen, PANEL, (0, 0, WIDTH, CANVAS_TOP))
    title = font_title.render("ELEMENTAL CANVAS", True, WHITE)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 43)))

    for number, info in ELEMENTS.items():
        draw_button(element_buttons[number], f"{number}. {info['name']}",
                    number == selected_element, info["color"])

    label = font_medium.render("Color", True, MUTED)
    screen.blit(label, (30, 167))
    current_color = ELEMENTS[selected_element]["color"]
    for rect, color in zip(swatch_rects, PALETTES[selected_element]):
        pygame.draw.rect(screen, color, rect, border_radius=6)
        if color == current_color:
            pygame.draw.rect(screen, WHITE, rect.inflate(6, 6), 2,
                             border_radius=8)

    hex_label = font_small.render("HEX #", True, MUTED)
    screen.blit(hex_label, (455, 168))
    pygame.draw.rect(screen, BACKGROUND, hex_input_rect, border_radius=7)
    pygame.draw.rect(screen, WHITE if hex_focused else BORDER,
                     hex_input_rect, 2, border_radius=7)
    color_preview = font_medium.render(hex_text if hex_text else "RRGGBB",
                                       True, WHITE if hex_text else MUTED)
    screen.blit(color_preview, (hex_input_rect.x + 10, hex_input_rect.y + 7))
    draw_button(apply_rect, "Apply")
    hint = font_small.render("Try #A0FF90", True, MUTED)
    screen.blit(hint, (775, 168))

    screen.blit(canvas_view, (0, CANVAS_TOP))
    pygame.draw.rect(screen, BORDER,
                     (0, CANVAS_TOP, WIDTH, CANVAS_HEIGHT), 2)

    pygame.draw.rect(screen, PANEL,
                     (0, GROUND, WIDTH, HEIGHT - GROUND))
    screen.blit(font_medium.render("Brush", True, WHITE), (30, 651))
    draw_button(brush_minus, "-")
    screen.blit(font_button.render(str(brush_size), True, WHITE), (243, 650))
    draw_button(brush_plus, "+")

    screen.blit(font_medium.render("Density", True, WHITE), (366, 651))
    draw_button(density_minus, "-")
    screen.blit(font_button.render(str(particle_density), True, WHITE),
                (536, 650))
    draw_button(density_plus, "+")
    draw_button(clear_rect, "Clear")
    draw_button(save_rect, "Save PNG", active=True, accent=GREEN)

    controls = font_small.render(
        "Drag to paint  |  1-4 elements  |  [ ] brush  |  - = density  |  C clear  |  S save",
        True, MUTED)
    screen.blit(controls, controls.get_rect(center=(WIDTH // 2, 706)))
    keys_hint = font_small.render("F11 fullscreen/windowed  |  Esc exit", True, MUTED)
    screen.blit(keys_hint, keys_hint.get_rect(center=(WIDTH // 2, 730)))
    if status_text and pygame.time.get_ticks() < status_until:
        message = font_small.render(status_text[:110], True, GREEN)
        screen.blit(message, message.get_rect(center=(WIDTH // 2, 751)))


running = True
while running:
    save_requested = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            position = event.pos
            if hex_input_rect.collidepoint(position):
                if not hex_focused:
                    hex_text = ""  # Click to replace the current HEX code.
                hex_focused = True
            else:
                hex_focused = False
                for number, rect in element_buttons.items():
                    if rect.collidepoint(position):
                        select_element(number)
                        break
                else:
                    for rect, color in zip(swatch_rects, PALETTES[selected_element]):
                        if rect.collidepoint(position):
                            set_color(color)
                            break
                    else:
                        if apply_rect.collidepoint(position):
                            apply_hex_color()
                        elif brush_minus.collidepoint(position):
                            brush_size = max(1, brush_size - 1)
                        elif brush_plus.collidepoint(position):
                            brush_size = min(6, brush_size + 1)
                        elif density_minus.collidepoint(position):
                            particle_density = max(1, particle_density - 1)
                        elif density_plus.collidepoint(position):
                            particle_density = min(12, particle_density + 1)
                        elif clear_rect.collidepoint(position):
                            clear_artwork()
                        elif save_rect.collidepoint(position):
                            save_requested = True
        elif event.type == pygame.KEYDOWN:
            # Toggle between fullscreen and windowed mode with F11.
            # Recreating the display is more reliable than toggle_fullscreen()
            # on some Windows/Pygame setups; the logical canvas size stays put.
            if event.key == pygame.K_F11:
                fullscreen = not fullscreen
                flags = pygame.SCALED | (pygame.FULLSCREEN if fullscreen else 0)
                screen = pygame.display.set_mode((WIDTH, HEIGHT), flags)
                show_status("Fullscreen" if fullscreen else "Windowed mode")
                continue
            if hex_focused:
                if event.key == pygame.K_RETURN:
                    apply_hex_color()
                elif event.key == pygame.K_ESCAPE:
                    hex_focused = False
                elif event.key == pygame.K_BACKSPACE:
                    hex_text = hex_text[:-1]
                # Unicode input supports both upper- and lowercase HEX digits.
                elif event.unicode and event.unicode.upper() in "0123456789ABCDEF":
                    if len(hex_text) < 6:
                        hex_text += event.unicode.upper()
            else:
                if event.key in (pygame.K_1, pygame.K_2,
                                 pygame.K_3, pygame.K_4):
                    select_element(event.key - pygame.K_0)
                elif event.key == pygame.K_LEFTBRACKET:
                    brush_size = max(1, brush_size - 1)
                elif event.key == pygame.K_RIGHTBRACKET:
                    brush_size = min(6, brush_size + 1)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    particle_density = max(1, particle_density - 1)
                elif event.key in (pygame.K_EQUALS, pygame.K_PLUS,
                                   pygame.K_KP_PLUS):
                    particle_density = min(12, particle_density + 1)
                elif event.key == pygame.K_c:
                    clear_artwork()
                elif event.key == pygame.K_s:
                    save_requested = True
                elif event.key == pygame.K_ESCAPE:
                    running = False

    if not running:
        break

    # Painting is restricted to the canvas: clicking buttons cannot leave marks.
    if pygame.mouse.get_pressed()[0]:
        mx, my = pygame.mouse.get_pos()
        if 0 <= mx < WIDTH and CANVAS_TOP <= my < GROUND:
            create_particles(mx, my)

    splashes = []
    for particle in particles:
        splashes.extend(particle.update())
        particle.paint_trail(paint_layer)
    particles.extend(splashes)
    particles = [p for p in particles if p.life > 0][-900:]

    canvas_view.blit(paint_layer, (0, 0))
    glow_layer.fill((0, 0, 0, 0))
    for particle in particles:
        particle.draw_glow(glow_layer)
    canvas_view.blit(glow_layer, (0, 0))
    for particle in particles:
        particle.draw(canvas_view)

    if save_requested:
        try:
            path = save_artwork(canvas_view)
            show_status(f"Saved: artwork/{path.name}", 5)
        except (OSError, pygame.error) as error:
            show_status(f"Save failed: {error}", 5)

    draw_interface()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

# The screens before the game starts: studio splash, main menu and settings.

import pygame

from drawing import draw_button, get_font, get_jensen_image, load_image
from settings import (
    MENU_PANEL_COLOR,
    MENU_PANEL_RECTANGLE,
    DIALOGUE_BOX_CORNER_RADIUS,
    MENU_JENSEN_EXPRESSION,
    MENU_JENSEN_CENTER_X,
    MENU_JENSEN_NOTE,
    MENU_JENSEN_NOTE_CENTER,
    MENU_JENSEN_ARROW_TIP,
    MENU_ARROW_COLOR,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BLACK,
    WHITE,
    NVIDIA_GREEN,
    STUDIO_NAME,
    STUDIO_SPLASH_MILLISECONDS,
    STUDIO_NAME_FONT_SIZE,
    GAME_TITLE,
    GAME_SUBTITLE,
    TITLE_FONT_SIZE,
    SUBTITLE_FONT_SIZE,
    MENU_BUTTON_WIDTH,
    MENU_BUTTON_HEIGHT,
    MENU_BUTTON_SPACING,
    MENU_BUTTONS_TOP,
)


def draw_studio_splash(screen, milliseconds_since_start):
    """Black screen where the studio name fades in, holds, then fades out."""
    screen.fill(BLACK)

    progress = milliseconds_since_start / STUDIO_SPLASH_MILLISECONDS  # 0.0 to 1.0
    if progress < 0.3:
        brightness = progress / 0.3  # fade in
    elif progress < 0.7:
        brightness = 1.0  # hold
    else:
        brightness = max(0.0, (1.0 - progress) / 0.3)  # fade out

    studio_text = get_font(STUDIO_NAME_FONT_SIZE).render(STUDIO_NAME, True, WHITE)
    studio_text.set_alpha(round(255 * brightness))
    screen.blit(studio_text, studio_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))


def draw_menu_buttons(screen, button_labels_and_keys):
    """Stack buttons in the middle of the screen. Returns a list of (button_rectangle, button_key)."""
    menu_buttons = []
    for button_number, (label, button_key) in enumerate(button_labels_and_keys):
        button_top = MENU_BUTTONS_TOP + button_number * (MENU_BUTTON_HEIGHT + MENU_BUTTON_SPACING)
        button_rectangle = pygame.Rect(0, button_top, MENU_BUTTON_WIDTH, MENU_BUTTON_HEIGHT)
        button_rectangle.centerx = SCREEN_WIDTH // 2
        draw_button(screen, button_rectangle, label)
        menu_buttons.append((button_rectangle, button_key))
    return menu_buttons


def draw_title(screen, title, subtitle):
    title_text = get_font(TITLE_FONT_SIZE).render(title, True, NVIDIA_GREEN)
    screen.blit(title_text, title_text.get_rect(center=(SCREEN_WIDTH // 2, 160)))
    subtitle_text = get_font(SUBTITLE_FONT_SIZE).render(subtitle, True, WHITE)
    screen.blit(subtitle_text, subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 240)))


def draw_dim_panel(screen, panel_rectangle):
    """A see-through dark box that makes text readable on top of busy backgrounds."""
    panel = pygame.Surface(panel_rectangle.size, pygame.SRCALPHA)
    pygame.draw.rect(panel, MENU_PANEL_COLOR, panel.get_rect(), border_radius=DIALOGUE_BOX_CORNER_RADIUS)
    screen.blit(panel, panel_rectangle)


def draw_arrow(screen, start, tip, color):
    """A thick line from start to tip, with a triangle arrowhead at the tip."""
    pygame.draw.line(screen, color, start, tip, 6)
    direction = (pygame.Vector2(tip) - pygame.Vector2(start)).normalize()
    side = pygame.Vector2(-direction.y, direction.x)  # points sideways from the line
    arrowhead_base = pygame.Vector2(tip) - direction * 26
    pygame.draw.polygon(screen, color, [tip, arrowhead_base + side * 14, arrowhead_base - side * 14])


def draw_jensen_with_note(screen):
    jensen_image = get_jensen_image(MENU_JENSEN_EXPRESSION, "day")
    screen.blit(jensen_image, jensen_image.get_rect(midbottom=(MENU_JENSEN_CENTER_X, SCREEN_HEIGHT)))

    note = get_font(SUBTITLE_FONT_SIZE).render(MENU_JENSEN_NOTE, True, MENU_ARROW_COLOR)
    note_rectangle = note.get_rect(center=MENU_JENSEN_NOTE_CENTER)
    draw_dim_panel(screen, note_rectangle.inflate(30, 20))
    screen.blit(note, note_rectangle)
    draw_arrow(screen, (note_rectangle.left - 25, note_rectangle.centery), MENU_JENSEN_ARROW_TIP, MENU_ARROW_COLOR)


def draw_main_menu(screen, background_path):
    screen.blit(load_image(background_path), (0, 0))
    draw_jensen_with_note(screen)
    draw_dim_panel(screen, MENU_PANEL_RECTANGLE)
    draw_title(screen, GAME_TITLE, GAME_SUBTITLE)
    return draw_menu_buttons(screen, [
        ("Play Game", "play_game"),
        ("Settings", "open_settings"),
        ("Exit", "exit_game"),
    ])


def draw_settings_menu(screen, background_path, is_music_on):
    screen.blit(load_image(background_path), (0, 0))
    draw_dim_panel(screen, MENU_PANEL_RECTANGLE)
    draw_title(screen, "Settings", "")
    music_label = "Music: On" if is_music_on else "Music: Off"
    return draw_menu_buttons(screen, [
        (music_label, "toggle_music"),
        ("Back", "back_to_main_menu"),
    ])

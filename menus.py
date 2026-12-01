# The screens before the game starts: studio splash, main menu and settings.

import functools

import pygame

from drawing import draw_button, draw_ui_panel, get_font, get_jensen_image, get_ui_icon, load_image, load_ui_image
from settings import (
    MENU_PANEL_RECTANGLE,
    UI_CORNER_SIZE,
    MENU_POINTER_ICON_SCALE,
    MENU_JENSEN_EXPRESSION,
    MENU_JENSEN_CENTER_X,
    MENU_JENSEN_NOTE,
    MENU_JENSEN_NOTE_CENTER,
    UI_TEXT_COLOR,
    TITLE_COLOR,
    MENU_BACKGROUND_PATH,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BLACK,
    WHITE,
    STUDIO_NAME,
    STUDIO_LOGO_PATH,
    STUDIO_LOGO_HEIGHT,
    STUDIO_SPLASH_MILLISECONDS,
    STUDIO_NAME_FONT_SIZE,
    GAME_TITLE,
    TITLE_FONT_SIZE,
    GAME_TITLE_FONT_SIZE,
    MENU_NOTE_FONT_SIZE,
    FONT_ANTIALIAS,
    MENU_BUTTON_WIDTH,
    MENU_BUTTON_HEIGHT,
    MENU_BUTTON_SPACING,
    MENU_BUTTONS_TOP,
)


@functools.cache  # scale the logo once, not every frame
def get_studio_logo():
    logo = load_image(STUDIO_LOGO_PATH)
    return pygame.transform.smoothscale_by(logo, STUDIO_LOGO_HEIGHT / logo.get_height())


def draw_studio_splash(screen, milliseconds_since_start):
    """Black screen where the turtle logo and studio name fade in, hold, then fade out."""
    screen.fill(BLACK)

    progress = milliseconds_since_start / STUDIO_SPLASH_MILLISECONDS  # 0.0 to 1.0
    if progress < 0.3:
        brightness = progress / 0.3  # fade in
    elif progress < 0.7:
        brightness = 1.0  # hold
    else:
        brightness = max(0.0, (1.0 - progress) / 0.3)  # fade out
    opacity = round(255 * brightness)

    logo = get_studio_logo()
    logo.set_alpha(opacity)
    screen.blit(logo, logo.get_rect(midbottom=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40)))

    studio_text = get_font(STUDIO_NAME_FONT_SIZE).render(STUDIO_NAME, FONT_ANTIALIAS, WHITE)
    studio_text.set_alpha(opacity)
    screen.blit(studio_text, studio_text.get_rect(midtop=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70)))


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


def draw_title(screen, title, font_size):
    """Green title centered in the panel above the buttons; long titles wrap onto several rows."""
    text_width_limit = MENU_PANEL_RECTANGLE.width - 2 * UI_CORNER_SIZE
    title_text = get_font(font_size).render(title, FONT_ANTIALIAS, TITLE_COLOR, None, text_width_limit)
    title_area_top = MENU_PANEL_RECTANGLE.top + UI_CORNER_SIZE
    title_area_bottom = MENU_BUTTONS_TOP - 20
    screen.blit(title_text, title_text.get_rect(center=(SCREEN_WIDTH // 2, (title_area_top + title_area_bottom) // 2)))


def draw_jensen_with_note(screen):
    """Jensen on the left, and a note with an arrow icon pointing at him."""
    jensen_image = get_jensen_image(MENU_JENSEN_EXPRESSION, "day")
    screen.blit(jensen_image, jensen_image.get_rect(midbottom=(MENU_JENSEN_CENTER_X, SCREEN_HEIGHT)))

    note = get_font(MENU_NOTE_FONT_SIZE).render(MENU_JENSEN_NOTE, FONT_ANTIALIAS, UI_TEXT_COLOR)
    pointer = get_ui_icon("back", MENU_POINTER_ICON_SCALE)  # the "back" icon is an arrow pointing left, at Jensen

    # One tooltip box holding [arrow] [note], so the arrow sits on the box and stays visible
    tooltip_width = pointer.get_width() + note.get_width() + 2 * UI_CORNER_SIZE
    tooltip_box = pygame.Rect(0, 0, tooltip_width, load_ui_image("tooltip").get_height())
    tooltip_box.center = MENU_JENSEN_NOTE_CENTER
    draw_ui_panel(screen, "tooltip", tooltip_box)

    pointer_rectangle = pointer.get_rect(midleft=(tooltip_box.left + UI_CORNER_SIZE // 2, tooltip_box.centery))
    screen.blit(pointer, pointer_rectangle)
    screen.blit(note, note.get_rect(midleft=(pointer_rectangle.right, tooltip_box.centery)))


def draw_main_menu(screen):
    screen.blit(load_image(MENU_BACKGROUND_PATH), (0, 0))
    draw_jensen_with_note(screen)
    draw_ui_panel(screen, "menu_panel", MENU_PANEL_RECTANGLE)
    draw_title(screen, GAME_TITLE, GAME_TITLE_FONT_SIZE)
    return draw_menu_buttons(screen, [
        ("Play Game", "play_game"),
        ("Settings", "open_settings"),
        ("Exit", "exit_game"),
    ])


def draw_settings_menu(screen, is_music_on):
    screen.blit(load_image(MENU_BACKGROUND_PATH), (0, 0))
    draw_ui_panel(screen, "menu_panel", MENU_PANEL_RECTANGLE)
    draw_title(screen, "Settings", TITLE_FONT_SIZE)
    music_label = "Music: On" if is_music_on else "Music: Off"
    return draw_menu_buttons(screen, [
        (music_label, "toggle_music"),
        ("Back", "back_to_main_menu"),
    ])

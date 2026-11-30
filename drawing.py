# Everything that puts pixels on the screen. Reads the game state, never changes it.
# Boxes and buttons are pictures from the UI kit in assets/ui/720p/ (see UI_THEME in settings.py).

import functools

import pygame

from actions import ACTIONS
from locations import LOCATIONS
from races import RACES
from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    UI_TEXT_COLOR,
    GAME_FONT_PATH,
    FONT_ANTIALIAS,
    MISSION_COMPLETE_COLOR,
    UI_THEME,
    UI_IMAGE_PATH_TEMPLATE,
    UI_CORNER_SIZE,
    JENSEN_IMAGE_PATH_TEMPLATE,
    JENSEN_SCALE,
    JENSEN_CENTER_X,
    TOP_BAR_MARGIN,
    TOP_BAR_HEIGHT,
    ATTRACTION_PANEL_WIDTH,
    BUTTONS_LEFT,
    BUTTONS_TOP,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_SPACING,
    BUTTON_FONT_SIZE,
    BUTTON_TEXT_COLOR,
    BUTTON_PRESS_ANIMATION_MILLISECONDS,
    DIALOGUE_BOX_BOTTOM_MARGIN,
    DIALOGUE_TEXT_PADDING,
    DIALOGUE_FONT_SIZE,
    DIALOGUE_TEXT_COLOR,
    GAME_OVER_BANNER_HEIGHT,
    GAME_OVER_FONT_SIZE,
    MISSION_FAILED_COLOR,
    MAX_ATTRACTION,
)


@functools.cache  # load each picture from disk once, not every frame
def load_image(image_path):
    return pygame.image.load(image_path).convert_alpha()


def load_ui_image(part_name):
    """One picture from the UI kit, e.g. "button_idle" -> assets/ui/720p/cream/el_ui_button_idle.png"""
    return load_image(UI_IMAGE_PATH_TEMPLATE.format(theme=UI_THEME, part=part_name))


@functools.cache  # stretch each part to each size once, not every frame
def get_ui_panel(part_name, width, height, corner_size=UI_CORNER_SIZE):
    """Stretch a UI picture to any size without stretching its corners ("9-slice" scaling).

    The picture is cut into a 3x3 grid. The four corners are copied as they are, the edges
    are stretched in one direction, and the middle is stretched in both. This keeps the
    pixel-art borders sharp at any size.
    """
    source = load_ui_image(part_name)
    source_width, source_height = source.get_size()
    stretched = pygame.Surface((width, height), pygame.SRCALPHA)

    # (start, size) of the left/middle/right columns and top/middle/bottom rows
    source_columns = [(0, corner_size), (corner_size, source_width - 2 * corner_size), (source_width - corner_size, corner_size)]
    source_rows = [(0, corner_size), (corner_size, source_height - 2 * corner_size), (source_height - corner_size, corner_size)]
    target_columns = [(0, corner_size), (corner_size, width - 2 * corner_size), (width - corner_size, corner_size)]
    target_rows = [(0, corner_size), (corner_size, height - 2 * corner_size), (height - corner_size, corner_size)]

    for (source_x, source_w), (target_x, target_w) in zip(source_columns, target_columns):
        for (source_y, source_h), (target_y, target_h) in zip(source_rows, target_rows):
            piece = source.subsurface((source_x, source_y, source_w, source_h))
            stretched.blit(pygame.transform.scale(piece, (target_w, target_h)), (target_x, target_y))
    return stretched


def draw_ui_panel(screen, part_name, rectangle, corner_size=UI_CORNER_SIZE):
    screen.blit(get_ui_panel(part_name, rectangle.width, rectangle.height, corner_size), rectangle)


@functools.cache
def get_ui_icon(icon_name, scale=1):
    """A UI icon such as "heart" or "back". scale=2 doubles it without blurring."""
    return pygame.transform.scale_by(load_ui_image(f"icon_{icon_name}_idle"), scale)


@functools.cache  # build each font size once, not every frame
def get_font(font_size):
    font = pygame.font.Font(GAME_FONT_PATH, font_size)
    font.align = pygame.FONT_CENTER  # center each row of wrapped text
    return font


def draw_background(screen, game_state):
    current_location = LOCATIONS[game_state.current_location_index]
    screen.blit(load_image(current_location["background"]), (0, 0))


@functools.cache  # scale each Jensen picture once, not every frame
def get_jensen_image(expression, lighting):
    image_path = JENSEN_IMAGE_PATH_TEMPLATE.format(expression=expression, lighting=lighting)
    # scale_by without "smooth" keeps the pixel art crisp instead of blurry
    return pygame.transform.scale_by(load_image(image_path), JENSEN_SCALE)


def draw_jensen(screen, game_state):
    lighting = LOCATIONS[game_state.current_location_index]["jensen_lighting"]
    jensen_image = get_jensen_image(game_state.jensen_expression, lighting)
    screen.blit(jensen_image, jensen_image.get_rect(midbottom=(JENSEN_CENTER_X, SCREEN_HEIGHT)))


def draw_attraction_meter(screen, game_state):
    """Top-left: a heart, the attraction number, and a slider whose thumb moves with attraction."""
    panel = pygame.Rect(TOP_BAR_MARGIN, TOP_BAR_MARGIN, ATTRACTION_PANEL_WIDTH, TOP_BAR_HEIGHT)
    draw_ui_panel(screen, "nameplate", panel)

    heart = get_ui_icon("heart")
    heart_rectangle = heart.get_rect(midleft=(panel.left + 14, panel.centery))
    screen.blit(heart, heart_rectangle)

    number = get_font(BUTTON_FONT_SIZE).render(f"{game_state.attraction}/{MAX_ATTRACTION}", FONT_ANTIALIAS, UI_TEXT_COLOR)
    number_rectangle = number.get_rect(midleft=(heart_rectangle.right + 10, panel.centery))
    screen.blit(number, number_rectangle)

    track_left = number_rectangle.left + 80  # fixed spot, so the slider doesn't jump when the number changes
    track = pygame.Rect(track_left, 0, panel.right - 18 - track_left, load_ui_image("slider_track_idle").get_height())
    track.centery = panel.centery
    draw_ui_panel(screen, "slider_track_idle", track, corner_size=8)

    thumb = load_ui_image("slider_thumb_idle")
    thumb_travel = track.width - thumb.get_width()  # how far the thumb can move from empty to full
    thumb_left = track.left + thumb_travel * game_state.attraction // MAX_ATTRACTION
    screen.blit(thumb, thumb.get_rect(left=thumb_left, centery=track.centery))


def draw_race_label(screen, game_state):
    """Top-right: your current race, level with the attraction meter."""
    current_race_name = RACES[game_state.current_race_index]["name"]
    race_text = get_font(BUTTON_FONT_SIZE).render(current_race_name, FONT_ANTIALIAS, UI_TEXT_COLOR)

    race_label_box = pygame.Rect(0, 0, race_text.get_width() + 2 * UI_CORNER_SIZE, TOP_BAR_HEIGHT)
    race_label_box.topright = (SCREEN_WIDTH - TOP_BAR_MARGIN, TOP_BAR_MARGIN)
    draw_ui_panel(screen, "nameplate", race_label_box)
    screen.blit(race_text, race_text.get_rect(center=race_label_box.center))


def draw_dialogue_box(screen, game_state):
    dialogue_image = load_ui_image("dialogue_wide")
    dialogue_box = dialogue_image.get_rect(midbottom=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - DIALOGUE_BOX_BOTTOM_MARGIN))
    screen.blit(dialogue_image, dialogue_box)

    # wraplength makes pygame split long lines onto several rows that fit inside the box
    text_width_limit = dialogue_box.width - 2 * DIALOGUE_TEXT_PADDING
    dialogue_text = get_font(DIALOGUE_FONT_SIZE).render(
        game_state.jensen_line, FONT_ANTIALIAS, DIALOGUE_TEXT_COLOR, None, text_width_limit
    )
    screen.blit(dialogue_text, dialogue_text.get_rect(center=dialogue_box.center))


def draw_button(screen, button_rectangle, text, is_pressed=False):
    """One button with centered text, used by the action buttons and the menus.
    Shows the "pressed" picture while pressed, "hover" while the mouse is over it, otherwise "idle"."""
    if is_pressed:
        button_state = "pressed"
    elif button_rectangle.collidepoint(pygame.mouse.get_pos()):
        button_state = "hover"
    else:
        button_state = "idle"
    draw_ui_panel(screen, f"button_{button_state}", button_rectangle)

    # long labels wrap onto a second row inside the button
    text_width_limit = button_rectangle.width - 2 * UI_CORNER_SIZE
    button_text = get_font(BUTTON_FONT_SIZE).render(text, FONT_ANTIALIAS, BUTTON_TEXT_COLOR, None, text_width_limit)
    screen.blit(button_text, button_text.get_rect(center=button_rectangle.center))


def is_button_being_pressed(game_state, action_key):
    """True for a short moment after this button was clicked, so it shows its "pressed" picture."""
    if game_state.last_pressed_action_key != action_key:
        return False
    time_since_press = pygame.time.get_ticks() - game_state.last_button_press_time
    return time_since_press < BUTTON_PRESS_ANIMATION_MILLISECONDS


def draw_action_buttons(screen, game_state):
    """Draw one button per unlocked action at the current location, then a Travel button.
    Returns a list of (button_rectangle, action_key) so game.py can check clicks."""
    current_location = LOCATIONS[game_state.current_location_index]
    unlocked_action_keys = [
        key for key in current_location["available_actions"]
        if game_state.attraction >= ACTIONS[key]["unlocks_at"]  # higher tiers appear as attraction rises
    ]
    button_labels_and_keys = [(ACTIONS[key]["button_text"], key) for key in unlocked_action_keys]
    next_location = LOCATIONS[(game_state.current_location_index + 1) % len(LOCATIONS)]
    button_labels_and_keys.append((f"Travel to: {next_location['name']}", "travel"))
    action_buttons = []

    for button_number, (button_label, action_key) in enumerate(button_labels_and_keys):
        button_top = BUTTONS_TOP + button_number * (BUTTON_HEIGHT + BUTTON_SPACING)
        button_rectangle = pygame.Rect(BUTTONS_LEFT, button_top, BUTTON_WIDTH, BUTTON_HEIGHT)
        draw_button(screen, button_rectangle, button_label, is_button_being_pressed(game_state, action_key))
        action_buttons.append((button_rectangle, action_key))

    return action_buttons


def draw_everything(screen, game_state):
    draw_background(screen, game_state)
    draw_jensen(screen, game_state)
    draw_attraction_meter(screen, game_state)
    draw_race_label(screen, game_state)
    draw_dialogue_box(screen, game_state)
    if game_state.is_game_over:
        draw_game_over_banner(screen, game_state)
        return []  # no buttons to click once the game is over
    return draw_action_buttons(screen, game_state)


def draw_game_over_banner(screen, game_state):
    """Takes the place of the action buttons after you ask about the chip formula."""
    banner = pygame.Rect(BUTTONS_LEFT, BUTTONS_TOP, BUTTON_WIDTH, GAME_OVER_BANNER_HEIGHT)
    draw_ui_panel(screen, "modal", banner)

    result_text = "MISSION COMPLETE" if game_state.did_win else "MISSION FAILED"
    result_color = MISSION_COMPLETE_COLOR if game_state.did_win else MISSION_FAILED_COLOR
    result = get_font(GAME_OVER_FONT_SIZE).render(result_text, FONT_ANTIALIAS, result_color)
    screen.blit(result, result.get_rect(center=(banner.centerx, banner.top + 60)))

    hint = get_font(BUTTON_FONT_SIZE).render("Click to return to the main menu", FONT_ANTIALIAS, UI_TEXT_COLOR)
    screen.blit(hint, hint.get_rect(center=(banner.centerx, banner.top + 120)))

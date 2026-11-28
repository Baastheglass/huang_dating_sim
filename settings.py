# All tunable numbers live here.

import pygame

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FRAMES_PER_SECOND = 60
WINDOW_TITLE = "Shift: A Jensen Huang Dating Sim"

STARTING_ATTRACTION = 30
MAX_ATTRACTION = 100
SHIFT_PENALTY = 5

# How strongly Jensen's feeling about your race scales an action's charm.
PREFERENCE_MULTIPLIER = {
    "loves": 2.0,
    "neutral": 0.5,
    "dislikes": -1.0,
}

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
NVIDIA_GREEN = (118, 185, 0)
DARK_GRAY = (40, 40, 40)

# Action buttons (stacked on the right side of the screen)
BUTTON_WIDTH = 460
BUTTON_HEIGHT = 50
BUTTON_SPACING = 10
BUTTONS_LEFT = SCREEN_WIDTH - BUTTON_WIDTH - 20
BUTTONS_TOP = 120
BUTTON_FONT_SIZE = 24
BUTTON_COLOR = DARK_GRAY
BUTTON_BORDER_COLOR = NVIDIA_GREEN
BUTTON_TEXT_COLOR = WHITE

# Attraction bar (top-left corner)
ATTRACTION_BAR_LEFT = 20
ATTRACTION_BAR_TOP = 20
ATTRACTION_BAR_WIDTH = 400
ATTRACTION_BAR_HEIGHT = 30
ATTRACTION_BAR_FILL_COLOR = NVIDIA_GREEN
ATTRACTION_BAR_EMPTY_COLOR = DARK_GRAY

# Dialogue box (bottom of the screen)
DIALOGUE_BOX_HEIGHT = 140
DIALOGUE_BOX_MARGIN = 20
DIALOGUE_FONT_SIZE = 30
DIALOGUE_BOX_COLOR = BLACK
DIALOGUE_TEXT_COLOR = WHITE

# Jensen (stands bottom-aligned, left of the action buttons)
# {expression} comes from dialogue.py, {lighting} from locations.py.
JENSEN_IMAGE_PATH_TEMPLATE = "assets/jensen/el_char_coastal_resident_casual_phone_{expression}_{lighting}.png"
JENSEN_SCALE = 2  # pixel art: a whole number keeps the pixels sharp
JENSEN_CENTER_X = 400

# Rounded corners and button press animation
DIALOGUE_BOX_CORNER_RADIUS = 30
BUTTON_PRESSED_COLOR = NVIDIA_GREEN
BUTTON_PRESS_SHRINK = 8  # pixels the button shrinks by at the start of the press
BUTTON_PRESS_ANIMATION_MILLISECONDS = 200

# Background music
# Tried in order; the first file that loads is played.
BACKGROUND_MUSIC_PATHS = [
    "assets/sounds/music.mp3",
    "assets/sounds/music_untagged.mp3",  # same song without its ID3 tag, in case the tag fails to load
]
BACKGROUND_MUSIC_VOLUME = 0.5  # 0.0 (silent) to 1.0 (full)

# Studio splash screen
STUDIO_NAME = "Turtle Games"
STUDIO_NAME_FONT_SIZE = 90
STUDIO_SPLASH_MILLISECONDS = 3000

# Main menu and settings screen
GAME_TITLE = "SHIFT"
GAME_SUBTITLE = "A Jensen Huang Dating Sim"
TITLE_FONT_SIZE = 120
SUBTITLE_FONT_SIZE = 40
MENU_BUTTON_WIDTH = 320
MENU_BUTTON_HEIGHT = 60
MENU_BUTTON_SPACING = 20
MENU_BUTTONS_TOP = 340
# The main menu and settings screen show one of these, switching to a different random one every few seconds.
MENU_BACKGROUND_PATHS = [
    "assets/backgrounds/menu_bg_1.png",
    "assets/backgrounds/menu_bg_2.png",
]
MENU_BACKGROUND_SECONDS = 8
# See-through dark box behind the menu title and buttons, so they stay readable on the backgrounds
MENU_PANEL_RECTANGLE = pygame.Rect(400, 70, 480, 530)
MENU_PANEL_COLOR = (0, 0, 0, 160)  # last number is opacity: 0 invisible, 255 solid

# Asking about the chip formula wins at or above this attraction, and loses below it.
ATTRACTION_NEEDED_FOR_FORMULA = 80
DIALOGUE_TEXT_PADDING = 40  # gap between wrapped dialogue text and the box edge

# Game over banner
GAME_OVER_FONT_SIZE = 56
MISSION_FAILED_COLOR = (230, 70, 70)

# Jensen on the main menu, with the arrow and note pointing at him
MENU_JENSEN_CENTER_X = 230
MENU_JENSEN_EXPRESSION = "smile"
MENU_JENSEN_NOTE = "We can't draw, please pretend this is Jensen Huang"
MENU_JENSEN_NOTE_CENTER = (890, 665)
MENU_JENSEN_ARROW_TIP = (335, 585)
MENU_ARROW_COLOR = (255, 215, 0)

# All tunable numbers live here.

import pygame

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FRAMES_PER_SECOND = 60
GAME_TITLE = "The time I got reincarnated and had to steal a secret GPU chip formula from Jensen Huang"
WINDOW_TITLE = GAME_TITLE
WINDOW_ICON_PATH = "assets/icon.png"  # pixel-art microchip heart, 256x256

STARTING_ATTRACTION = 30
MAX_ATTRACTION = 100
SHIFT_PENALTY = 5

# How strongly Jensen's feeling about your race scales an action's charm.
PREFERENCE_MULTIPLIER = {
    "loves": 2.0,
    "neutral": 0.5,
    "dislikes": -1.0,
}

# Asking about the chip formula wins at or above this attraction, and loses below it.
ATTRACTION_NEEDED_FOR_FORMULA = 80

# Jensen's tone follows the attraction bar (race only decides whether the bar goes up or down):
#   below 30 -> insults ("dislikes" lines), 30 to 59 -> neutral lines, 60 and up -> warm ("loves" lines)
NEUTRAL_REPLIES_FROM_ATTRACTION = 30
WARM_REPLIES_FROM_ATTRACTION = 60

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
# Text on the cream UI has to be dark to be readable
UI_TEXT_COLOR = (32, 58, 74)  # the cream kit's own dark border color
TITLE_COLOR = (64, 120, 0)  # a darker NVIDIA green, readable on cream
MISSION_COMPLETE_COLOR = TITLE_COLOR
MISSION_FAILED_COLOR = (170, 40, 40)

# Font: one 8-bit pixel font for all text (VT323, SIL Open Font License: see assets/fonts/VT323-OFL.txt)
GAME_FONT_PATH = "assets/fonts/VT323-Regular.ttf"
FONT_ANTIALIAS = False  # pixel fonts look crisp without smoothing

# UI kit: every box and button is a picture from assets/ui/720p/<theme>/
UI_THEME = "cream"  # only the parts the game uses are kept on disk
UI_IMAGE_PATH_TEMPLATE = "assets/ui/720p/{theme}/el_ui_{part}.png"
UI_CORNER_SIZE = 24  # pixels at each corner of a UI picture that are never stretched

# Top bar: attraction meter (top-left) and race label (top-right)
TOP_BAR_MARGIN = 16
TOP_BAR_HEIGHT = 48  # the nameplate picture's real height
ATTRACTION_PANEL_WIDTH = 440

# Action buttons (stacked on the right side of the screen)
BUTTON_WIDTH = 560  # wide enough for the longest action text on two rows
BUTTON_HEIGHT = 53  # tall enough for two rows of the pixel font
BUTTON_SPACING = 4  # 8 buttons (6 actions + formula + travel) must fit above the dialogue box
BUTTONS_LEFT = SCREEN_WIDTH - BUTTON_WIDTH - TOP_BAR_MARGIN
BUTTONS_TOP = 76
BUTTON_FONT_SIZE = 22
BUTTON_TEXT_COLOR = UI_TEXT_COLOR
BUTTON_PRESS_ANIMATION_MILLISECONDS = 200  # how long a clicked button shows its "pressed" picture

# Dialogue box (bottom of the screen; drawn at the dialogue_wide picture's real size, 1216x168)
DIALOGUE_BOX_BOTTOM_MARGIN = 16
DIALOGUE_TEXT_PADDING = 48  # gap between wrapped dialogue text and the box edge
DIALOGUE_FONT_SIZE = 34
DIALOGUE_TEXT_COLOR = UI_TEXT_COLOR

# Game over banner (takes the place of the action buttons)
GAME_OVER_BANNER_HEIGHT = 170
GAME_OVER_FONT_SIZE = 64

# Jensen (stands bottom-aligned, left of the action buttons)
# {expression} comes from dialogue.py, {lighting} from locations.py.
JENSEN_IMAGE_PATH_TEMPLATE = "assets/jensen/el_char_coastal_resident_casual_phone_{expression}_{lighting}.png"
JENSEN_SCALE = 2  # pixel art: a whole number keeps the pixels sharp
JENSEN_CENTER_X = 400

# Background music
# Tried in order; the first file that loads is played.
BACKGROUND_MUSIC_PATHS = [
    "assets/sounds/music.mp3",
    "assets/sounds/music_untagged.mp3",  # same song without its ID3 tag, in case the tag fails to load
]
BACKGROUND_MUSIC_VOLUME = 0.5  # 0.0 (silent) to 1.0 (full)

# Sound effects
CLICK_SOUND_PATH = "assets/sounds/click_button.wav"  # every button click, in the menus and in the game
SOUND_EFFECTS_VOLUME = 0.8  # 0.0 (silent) to 1.0 (full)

# Studio splash screen
STUDIO_NAME = "Reptilian Studios"
STUDIO_NAME_FONT_SIZE = 90
# turtle.webp with its fake checkerboard background, watermarks and shadow removed
STUDIO_LOGO_PATH = "assets/turtle_logo.png"
STUDIO_LOGO_HEIGHT = 220
STUDIO_SPLASH_MILLISECONDS = 3000

# Main menu and settings screen
GAME_TITLE_FONT_SIZE = 40  # the long game name wraps onto 4 rows in the menu panel
TITLE_FONT_SIZE = 120  # the Settings screen heading
MENU_NOTE_FONT_SIZE = 34
MENU_BUTTON_WIDTH = 320
MENU_BUTTON_HEIGHT = 60
MENU_BUTTON_SPACING = 20
MENU_BUTTONS_TOP = 340
MENU_BACKGROUND_PATH = "assets/backgrounds/menu_bg_2.png"  # used by the main menu and settings screen
MENU_PANEL_RECTANGLE = pygame.Rect(400, 70, 480, 530)  # the menu_panel picture behind the title and buttons

# Jensen on the main menu, with a note and a "back" arrow icon pointing at him
MENU_JENSEN_CENTER_X = 230
MENU_JENSEN_EXPRESSION = "smile"
MENU_JENSEN_NOTE = "We can't draw, please pretend this is Jensen Huang"
MENU_JENSEN_NOTE_CENTER = (800, 665)
MENU_POINTER_ICON_SCALE = 2  # the arrow icon is small, so it's drawn twice as big

# Holds everything that changes while playing.

import random

from settings import (
    STARTING_ATTRACTION,
    MAX_ATTRACTION,
    PREFERENCE_MULTIPLIER,
    SHIFT_PENALTY,
    ATTRACTION_NEEDED_FOR_FORMULA,
    NEUTRAL_REPLIES_FROM_ATTRACTION,
    WARM_REPLIES_FROM_ATTRACTION,
)
from dialogue import (
    OPENING_LINE,
    TRAVEL_LINE,
    REACTION_LINES,
    SHIFT_LINES,
    WIN_LINES,
    LOSE_LINES_IN_HIS_OFFICE,
    LOSE_LINES_ANYWHERE_ELSE,
)
from races import RACES
from locations import LOCATIONS
from actions import ACTIONS


def pick_jensen_preferences():
    """One random race is his favorite; every other race is randomly neutral or disliked."""
    favorite_race = random.choice(RACES)["name"]
    preferences = {}
    for race in RACES:
        if race["name"] == favorite_race:
            preferences[race["name"]] = "loves"
        else:
            preferences[race["name"]] = random.choice(["neutral", "dislikes"])
    return preferences


class GameState:
    def __init__(self):
        self.attraction = STARTING_ATTRACTION
        self.current_race_index = 0
        self.current_location_index = 0
        self.jensen_line = OPENING_LINE["line"]
        self.jensen_expression = OPENING_LINE["expression"]  # which Jensen picture to show
        # race name -> "loves" / "neutral" / "dislikes"
        self.jensen_preference_for_race = pick_jensen_preferences()
        self.is_game_over = False
        self.did_win = False
        # For the button press animation in drawing.py
        self.last_pressed_action_key = None
        self.last_button_press_time = 0

    def shift_race(self):
        self.current_race_index = (self.current_race_index + 1) % len(RACES)
        self.attraction = max(0, self.attraction - SHIFT_PENALTY)
        new_race_name = RACES[self.current_race_index]["name"]
        self.jensen_says(SHIFT_LINES[new_race_name])

    def perform_action(self, action_key):
        if action_key == "ask_formula":
            self.ask_for_chip_formula()
            return

        # How he feels about your race decides whether attraction goes up or down...
        current_race_name = RACES[self.current_race_index]["name"]
        feeling_about_race = self.jensen_preference_for_race[current_race_name]
        attraction_change = ACTIONS[action_key]["base_charm"] * PREFERENCE_MULTIPLIER[feeling_about_race]
        new_attraction = round(self.attraction + attraction_change)
        self.attraction = max(0, min(MAX_ATTRACTION, new_attraction))

        # ...and the new attraction decides how nicely he answers.
        self.jensen_says(REACTION_LINES[action_key][self.reply_tone()])

    def reply_tone(self):
        """Which column of REACTION_LINES to use, based on the attraction bar (not on race)."""
        if self.attraction >= WARM_REPLIES_FROM_ATTRACTION:
            return "loves"
        if self.attraction >= NEUTRAL_REPLIES_FROM_ATTRACTION:
            return "neutral"
        return "dislikes"

    def travel_to_next_location(self):
        self.current_location_index = (self.current_location_index + 1) % len(LOCATIONS)
        new_location_name = LOCATIONS[self.current_location_index]["name"]
        self.jensen_line = TRAVEL_LINE["line"].format(location_name=new_location_name)
        self.jensen_expression = TRAVEL_LINE["expression"]

    def ask_for_chip_formula(self):
        """Ends the game. Jensen hands it over only if he's attracted enough."""
        self.is_game_over = True
        self.did_win = self.attraction >= ATTRACTION_NEEDED_FOR_FORMULA
        if self.did_win:
            self.jensen_says(random.choice(WIN_LINES))
        elif LOCATIONS[self.current_location_index]["is_his_office"]:
            self.jensen_says(random.choice(LOSE_LINES_IN_HIS_OFFICE))
        else:
            self.jensen_says(random.choice(LOSE_LINES_ANYWHERE_ELSE))

    def jensen_says(self, spoken):
        """spoken is one entry from dialogue.py: {"line": ..., "expression": ...}"""
        self.jensen_line = spoken["line"]
        self.jensen_expression = spoken["expression"]

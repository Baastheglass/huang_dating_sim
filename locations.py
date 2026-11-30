# Every place the date can happen. Data only, no logic.
# available_actions: keys from actions.ACTIONS. Each of the 36 actions is used at exactly one location,
#   and every location mixes tiers, so it always has something to do at 0% attraction.
# "ask_formula" is listed at every location; drawing.py adds the Travel button after it.
# jensen_lighting: which version of Jensen matches the picture's light: "day", "sunset" or "night".
# is_his_office: losing here uses the "in his office" lose lines from dialogue.py.

LOCATIONS = [
    {
        "name": "Coffeeshop in San Francisco",
        "background": "assets/backgrounds/coffeeshop.png",
        "jensen_lighting": "day",
        "is_his_office": False,
        "available_actions": ["offer_coffee", "pineapple_pizza", "worst_bug_story", "sentient_potato",
                              "aliens_are_real", "anti_aging_cream", "ask_formula"],
    },
    {
        "name": "His office",
        "background": "assets/backgrounds/office.png",
        "jensen_lighting": "day",
        "is_his_office": True,
        "available_actions": ["ask_whats_next", "ask_explain_like_junior", "offer_help_real_problem",
                              "ask_formula_as_colleague", "open_source_beats_closed", "board_of_directors", "ask_formula"],
    },
    {
        "name": "Technology conference",
        "background": "assets/backgrounds/tech_conference.png",
        "jensen_lighting": "day",
        "is_his_office": False,
        "available_actions": ["ask_keynote_strategy", "talk_cuda_engine", "ai_scaling_tire_degradation",
                              "challenge_accelerated_computing", "lost_job_to_ai", "email_interpretive_dance", "ask_formula"],
    },
    {
        "name": "A Four Seasons hotel lobby",
        "background": "assets/backgrounds/four_seasons_lobby.png",
        "jensen_lighting": "sunset",
        "is_his_office": False,
        "available_actions": ["compliment_jacket_tailor", "how_many_jackets", "tease_jacket_uniform",
                              "rebrand_as_steve", "colonoscopy_doctor", "fitness_trainer", "ask_formula"],
    },
    {
        "name": "Ji Yuan Sichuan Restaurant",
        "background": "assets/backgrounds/sichuan_restaurant.png",
        "jensen_lighting": "day",
        "is_his_office": False,
        "available_actions": ["go_quiet", "elbows_or_knees", "vegans", "dog_eat_grandma",
                              "free_gpu_deadpan", "vegan_or_hitler", "ask_formula"],
    },
    {
        "name": "Taipei's Linjiang Street Night Market",
        "background": "assets/backgrounds/night_market.png",
        "jensen_lighting": "night",
        "is_his_office": False,
        "available_actions": ["penguin_or_horses", "joke_gpus_gaming_pc", "ask_about_family",
                              "ghosts_are_real", "government_brain_chips", "confess_spy", "ask_formula"],
    },
]

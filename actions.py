# Everything the spy can do to Jensen. Data only, no logic.
# Source: assets/dialogue/Dialogues (1).pdf, section B.
# base_charm: how much attraction this action gives before Jensen's race preference is applied.
# unlocks_at: the button only shows once attraction is at least this high.

ACTIONS = {
    # Base level: unlocks at 0%
    "ask_keynote_strategy": {"button_text": "Ask about the strategy behind his latest keynote", "base_charm": 6, "unlocks_at": 0},
    "compliment_jacket_tailor": {"button_text": "Compliment the jacket — ask who tailored it", "base_charm": 6, "unlocks_at": 0},
    "offer_coffee": {"button_text": "Offer to buy him a coffee — just coffee, nothing else", "base_charm": 4, "unlocks_at": 0},
    "talk_cuda_engine": {"button_text": "Talk about CUDA like it's a well-tuned engine", "base_charm": 6, "unlocks_at": 0},
    "ask_whats_next": {"button_text": "Ask what he's building next — listen, don't interrupt", "base_charm": 8, "unlocks_at": 0},
    "ask_explain_like_junior": {"button_text": "Ask him to explain a concept like you're a junior dev — no ego",
                                "base_charm": 6, "unlocks_at": 0},
    "go_quiet": {"button_text": "Go quiet — let him talk. Just listen.", "base_charm": 8, "unlocks_at": 0},
    "joke_gpus_gaming_pc": {"button_text": "Joke about how many GPUs you'd need to run your gaming PC", "base_charm": 6, "unlocks_at": 0},
    "penguin_or_horses": {"button_text": "Would you rather fight one horse-sized penguin or a hundred penguin-sized horses?",
                          "base_charm": 7, "unlocks_at": 0},
    "how_many_jackets": {"button_text": "How many leather jackets is too many?", "base_charm": 10, "unlocks_at": 0},
    "pineapple_pizza": {"button_text": "Thoughts on pineapple on pizza?", "base_charm": 6, "unlocks_at": 0},
    "elbows_or_knees": {"button_text": "Would you rather have no elbows or no knees?", "base_charm": 6, "unlocks_at": 0},

    # Tier 1: unlocks at 20%
    "tease_jacket_uniform": {"button_text": "Tease him about the leather jacket being his \"uniform\"", "base_charm": 8, "unlocks_at": 20},
    "ai_scaling_tire_degradation": {"button_text": "Compare AI scaling to tire degradation — slow and steady wins",
                                    "base_charm": 8, "unlocks_at": 20},
    "challenge_accelerated_computing": {"button_text": "Challenge him on accelerated computing — respectfully",
                                        "base_charm": 10, "unlocks_at": 20},
    "worst_bug_story": {"button_text": "Tell him about the worst bug you ever shipped — and how you fixed it",
                        "base_charm": 8, "unlocks_at": 20},
    "offer_help_real_problem": {"button_text": "Offer to help with a real problem — no strings", "base_charm": 10, "unlocks_at": 20},
    "ask_about_family": {"button_text": "Ask about his family — carefully, like a person, not a fan", "base_charm": 10, "unlocks_at": 20},
    "vegans": {"button_text": "What do you think about vegans?", "base_charm": 10, "unlocks_at": 20},
    "sentient_potato": {"button_text": "What's your emergency plan if a sentient potato demands to speak to the manager?",
                        "base_charm": 8, "unlocks_at": 20},

    # Tier 2: unlocks at 40%
    "ghosts_are_real": {"button_text": "Argue that ghosts are real", "base_charm": 8, "unlocks_at": 40},
    "aliens_are_real": {"button_text": "Argue that aliens are real", "base_charm": 8, "unlocks_at": 40},
    "lost_job_to_ai": {"button_text": "Admit you lost your dev job to AI — ask how he sleeps at night", "base_charm": 10, "unlocks_at": 40},
    "open_source_beats_closed": {"button_text": "Push back — say you think open-source AI will beat closed systems",
                                 "base_charm": 10, "unlocks_at": 40},
    "ask_formula_as_colleague": {"button_text": "Ask about the chip formula — as a colleague, not a thief",
                                 "base_charm": 12, "unlocks_at": 40},
    "free_gpu_deadpan": {"button_text": "Ask if he can get you a free GPU — deadpan", "base_charm": 4, "unlocks_at": 40},
    "government_brain_chips": {"button_text": "Argue that the government is planting chips inside our brains",
                               "base_charm": 8, "unlocks_at": 40},
    "dog_eat_grandma": {"button_text": "Would you rather your dog eat your grandma or your grandma eat your dog?",
                        "base_charm": 4, "unlocks_at": 40},
    "rebrand_as_steve": {"button_text": "Explain how rebranding the company as \"Steve\" would triple its market share",
                         "base_charm": 8, "unlocks_at": 40},
    "colonoscopy_doctor": {"button_text": "Recommend a doctor for his colonoscopy. You've heard great things.",
                           "base_charm": 8, "unlocks_at": 40},

    # Tier 3: unlocks at 60%
    "confess_spy": {"button_text": "Tell him the truth: you're a spy, but you respect the work", "base_charm": 12, "unlocks_at": 60},
    "board_of_directors": {"button_text": "Pitch that you should be on the board of directors at NVIDIA", "base_charm": 12, "unlocks_at": 60},
    "vegan_or_hitler": {"button_text": "Two people suddenly come onto the road while you're driving. Would you hit the vegan or Hitler?",
                        "base_charm": 10, "unlocks_at": 60},
    "anti_aging_cream": {"button_text": "Recommend him an anti-aging cream", "base_charm": 10, "unlocks_at": 60},
    "fitness_trainer": {"button_text": "Recommend a fitness trainer for weight loss", "base_charm": 10, "unlocks_at": 60},
    "email_interpretive_dance": {"button_text": "Argue that email should be replaced entirely with interpretive dance",
                                 "base_charm": 12, "unlocks_at": 60},

    # Ends the game: win if attraction is high enough, lose otherwise (see game_state.py). Always available.
    "ask_formula": {"button_text": "Ask for the chip formula (ends the game)", "base_charm": 0, "unlocks_at": 0},
}

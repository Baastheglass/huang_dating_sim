# Every line Jensen says, and the face he makes while saying it. Data only, no logic.
# Source: assets/dialogue/Dialogues.pdf, sections B, F and 6.
#
# "expression" picks the Jensen picture. It must be one of:
#   neutral, smile, laughing, surprised, embarrassed, worried, sad, annoyed

OPENING_LINE = {"line": "Hey there! Wanna go throw fistfuls of yogurt at pigeons?", "expression": "smile"}

# Shown when you travel. {location_name} is filled in with where you're going.
TRAVEL_LINE = {"line": "*You and Jensen head over to {location_name}*", "expression": "neutral"}

# REACTION_LINES[action_key][reaction_level]
# reaction_level is one of: "loves", "neutral", "dislikes"
REACTION_LINES = {
    "compliment_jacket": {
        "loves": {"line": "*blushes cutely* It's legendary right?", "expression": "embarrassed"},
        "neutral": {"line": "*nods* Thank you. I like to keep my style modern.", "expression": "smile"},
        "dislikes": {"line": "If you're trying to suck up to me for details on our next NVIDIA chip, it's not working.",
                     "expression": "annoyed"},
    },
    "talk_cuda": {
        "loves": {"line": "*lights up* CUDA is our crowning achievement, the very heart of what makes NVIDIA "
                          "indispensable to the world *goes on a rant for the next 20 mins*",
                  "expression": "laughing"},
        "neutral": {"line": "*friendly* It's a good industry standard.", "expression": "smile"},
        "dislikes": {"line": "*he smirks* Oh, what's the one feature you think is missing from our current "
                             "development kit?... No idea? Thought so.",
                     "expression": "annoyed"},
    },
    "defecate": {
        "loves": {"line": "I'll forgive you just this once.", "expression": "sad"},
        "neutral": {"line": "*Seethes furiously*", "expression": "annoyed"},
        "dislikes": {"line": "He throws it back.", "expression": "annoyed"},
    },
    "talk_physical_ai": {
        "loves": {"line": "*enthusiastic* What do you want to talk about?", "expression": "laughing"},
        "neutral": {"line": "*polite* I think robotics is an interesting direction for us to explore.",
                    "expression": "neutral"},
        "dislikes": {"line": "You seem to be all for the hype and not the vision.", "expression": "annoyed"},
    },
    "talk_ai_healthcare": {
        "loves": {"line": "*BEAMING* Oh dear, I am so glad you asked.", "expression": "laughing"},
        "neutral": {"line": "*fakes a smile* Yea, that is one take on it.", "expression": "smile"},
        "dislikes": {"line": "*looks mortified* I wish you to be the first patient of our most disgraceful model.",
                     "expression": "surprised"},
    },
    "tell_knock_knock_joke": {
        "loves": {"line": "*playful* Who's there?", "expression": "smile"},
        "neutral": {"line": "*polite smile* I think we should continue this conversation some other time.",
                    "expression": "neutral"},
        "dislikes": {"line": "How old did you say you were again?", "expression": "annoyed"},
    },
    "insult_shoes": {
        "loves": {"line": "*laughs and fires back*", "expression": "laughing"},
        "neutral": {"line": "*mild surprise*", "expression": "surprised"},
        "dislikes": {"line": "*his eyes narrow and his lips purse*", "expression": "annoyed"},
    },
    "ask_to_smell_feet": {
        "loves": {"line": "*bursts out in fits of laughter* Everyone has their quirks.", "expression": "laughing"},
        "neutral": {"line": "*half laugh* Wow, you really just asked me that. Back to what I was saying...",
                    "expression": "embarrassed"},
        "dislikes": {"line": "No, are you crazy?!", "expression": "surprised"},
    },
    "talk_accelerated_computing": {
        "loves": {"line": "*thrilled* That's where our architecture thrives: smashing billions of calculations at once!",
                  "expression": "laughing"},
        "neutral": {"line": "*gives a crisp rehearsed explanation on the topic*", "expression": "neutral"},
        "dislikes": {"line": "*he points out your mistake bluntly* That mistake is a death sentence in an "
                             "engineering meeting.",
                     "expression": "annoyed"},
    },
    "talk_about_wife": {
        "loves": {"line": "She's doing great, thank you for asking.", "expression": "smile"},
        "neutral": {"line": "Personal matters are best kept private.", "expression": "neutral"},
        "dislikes": {"line": "Keep my wife's name out of your mouth!", "expression": "annoyed"},
    },
    "challenge_hot_pepper": {
        "loves": {"line": "*laughs heartily* Resilience makes a person stronger. This hot pepper is not going to "
                          "stand in my path for greatness.",
                  "expression": "laughing"},
        "neutral": {"line": "I prefer to take impossibly hard challenges.", "expression": "smile"},
        "dislikes": {"line": "I see no reason for this childish challenge.", "expression": "annoyed"},
    },
    "rave_about_being_fan": {
        "loves": {"line": "As you should be.", "expression": "smile"},
        "neutral": {"line": "Thank you *politely smiles*", "expression": "smile"},
        "dislikes": {"line": "You're a real suck-up.", "expression": "annoyed"},
    },
    "make_finger_gun": {
        "loves": {"line": "*Makes one right back at you*", "expression": "laughing"},
        "neutral": {"line": "*looks visibly confused*", "expression": "surprised"},
        "dislikes": {"line": "Are you threatening me?", "expression": "worried"},
    },
}

SHIFT_LINES = [
    {"line": "You look a bit... different. Feeling under the weather?", "expression": "worried"},
    {"line": "*Stares blankly*", "expression": "neutral"},
    {"line": "Can I get credentials to use your face?", "expression": "surprised"},
    {"line": "I could've sworn you were wearing something else just a moment ago... "
             "Anyways, where did you say your hometown was?",
     "expression": "neutral"},
    {"line": "Are you a reptile? You will make a fortune in politics.", "expression": "laughing"},
    {"line": "Did you change your hair?", "expression": "surprised"},
]

# Said when you ask about the chip formula. One is picked at random.
WIN_LINES = [
    {"line": "Greatness comes from character and you, my friend, have the character and the foresight. "
             "You have a bright future. Take this.",
     "expression": "smile"},
    {"line": "Oh, yeah, could you hold onto this for me?", "expression": "neutral"},
    {"line": "Here, take the chip. You deserve it, my child.", "expression": "smile"},
    {"line": "You're the only person I trust with this revolutionary breakthrough. "
             "Take it and make sure they don't steal it.",
     "expression": "worried"},
]

LOSE_LINES = [
    {"line": "*Waves security over cutely*", "expression": "smile"},
    {"line": "I think it's time for you to leave. Security, please escort this person out.", "expression": "annoyed"},
    {"line": "My will to survive exceeds everyone else's to kill me. No, I will not hand the chip over.",
     "expression": "annoyed"},
]

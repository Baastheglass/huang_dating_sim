# Every line Jensen says, and the face he makes while saying it. Data only, no logic.
# Source: assets/dialogue/Dialogues (1).pdf, sections B, F and 6.
#
# "expression" picks the Jensen picture. It must be one of:
#   neutral, smile, laughing, surprised, embarrassed, worried, sad, annoyed

OPENING_LINE = {"line": "Hey there! Wanna go throw fistfuls of yogurt at pigeons?", "expression": "smile"}

# Shown when you travel. {location_name} is filled in with where you're going.
TRAVEL_LINE = {"line": "*You and Jensen head over to {location_name}*", "expression": "neutral"}

# REACTION_LINES[action_key][reply_tone]
# reply_tone is one of: "loves", "neutral", "dislikes", picked from the attraction bar (see GameState.reply_tone)
REACTION_LINES = {
    # Base level
    "ask_keynote_strategy": {
        "loves": {"line": "*He leans in* We could talk about this for hours.", "expression": "smile"},
        "neutral": {"line": "*forced smile* I will forward you the deck.", "expression": "neutral"},
        "dislikes": {"line": "Okay, know-it-all — tell me what a keynote is. Forget the keynote. What's a key, dear?",
                     "expression": "annoyed"},
    },
    "compliment_jacket_tailor": {
        "loves": {"line": "*Blushes cutely* Do you want it? Wait, let me take it off.", "expression": "embarrassed"},
        "neutral": {"line": "*zoned out, nods absently*", "expression": "neutral"},
        "dislikes": {"line": "*He sighs* For God's sake — it's a jacket. Ask me something that matters.",
                     "expression": "annoyed"},
    },
    "offer_coffee": {
        "loves": {"line": "*tries to hide his enormous smile* Wait, I will get the keys.", "expression": "embarrassed"},
        "neutral": {"line": "No, but thank you for the offer.", "expression": "neutral"},
        "dislikes": {"line": "No — that is something lazy people do. Then again, you would know. No offence.",
                     "expression": "annoyed"},
    },
    "talk_cuda_engine": {
        "loves": {"line": "CUDA is my babbyyyyy, I am so glad someone gets it!", "expression": "laughing"},
        "neutral": {"line": "Yea I know, I mean, I built it.", "expression": "neutral"},
        "dislikes": {"line": "C-U-D-A. That's how it's spelled. Does that answer your question, little boy?",
                     "expression": "annoyed"},
    },
    "ask_whats_next": {
        "loves": {"line": "*BEAMING* Oh dear, I am so glad you asked.", "expression": "laughing"},
        "neutral": {"line": "*fakes a smile* Nothing much, honestly.", "expression": "smile"},
        "dislikes": {"line": "A brain for you to use.", "expression": "annoyed"},
    },
    "ask_explain_like_junior": {
        "loves": {"line": "No, I won't allow you to demean yourself like that.", "expression": "smile"},
        "neutral": {"line": "Sure, so....... Can you google it please? My head hurts.", "expression": "worried"},
        "dislikes": {"line": "Don't overestimate me — I won't be able to get it past your thick skull.",
                     "expression": "annoyed"},
    },
    "go_quiet": {
        "loves": {"line": "*stares in awe*", "expression": "surprised"},
        "neutral": {"line": "This is awkward.", "expression": "embarrassed"},
        "dislikes": {"line": "Thank God you finally shut up — bless my ears and stay like this.", "expression": "annoyed"},
    },
    "joke_gpus_gaming_pc": {
        "loves": {"line": "No no no no no, I bet your gaming PC is worth more than my entire empire.",
                  "expression": "laughing"},
        "neutral": {"line": "Yea I mean, you improve every day, right?", "expression": "smile"},
        "dislikes": {"line": "Still not as many as your jelly brain would need.", "expression": "annoyed"},
    },
    "penguin_or_horses": {
        "loves": {"line": "Hmm, I think I can take on both *he says confidently*", "expression": "smile"},
        "neutral": {"line": "How old did you say you are?", "expression": "surprised"},
        "dislikes": {"line": "I think I need to study your brain to figure out what HUMANS should NOT do.",
                     "expression": "annoyed"},
    },
    "how_many_jackets": {
        "loves": {"line": "There is no such thing, baby!!!", "expression": "laughing"},
        "neutral": {"line": "It's like you never aged mentally past 5.", "expression": "neutral"},
        "dislikes": {"line": "As many as it would take to choke you.", "expression": "annoyed"},
    },
    "pineapple_pizza": {
        "loves": {"line": "If you asked me to give it a chance, then I'd try it.", "expression": "smile"},
        "neutral": {"line": "People have free will. They can eat whatever they want.", "expression": "neutral"},
        "dislikes": {"line": "Disgusting taste. But I am sure you must like it, right?", "expression": "annoyed"},
    },
    "elbows_or_knees": {
        "loves": {"line": "You can take everything but NVIDIA and my leather jacket.", "expression": "laughing"},
        "neutral": {"line": "I'm not sure how to respond to this.", "expression": "surprised"},
        "dislikes": {"line": "I would rather have no eyes so I don't have to see your damn face.", "expression": "annoyed"},
    },

    # Tier 1
    "tease_jacket_uniform": {
        "loves": {"line": "*smirks* So you wanna play, huh? Alright, I will play.", "expression": "smile"},
        "neutral": {"line": "Uhmm no, it's actually... nevermind.", "expression": "embarrassed"},
        "dislikes": {"line": "A uniform? Right. Can you look in the mirror over there?", "expression": "annoyed"},
    },
    "ai_scaling_tire_degradation": {
        "loves": {"line": "*enthusiastic* Work for me, actually be the CEO.", "expression": "laughing"},
        "neutral": {"line": "*polite* Yea, good take I guess.", "expression": "neutral"},
        "dislikes": {"line": "I wish I had a car right now so I could run it over you.", "expression": "annoyed"},
    },
    "challenge_accelerated_computing": {
        "loves": {"line": "Yea, you are so right. I need to reconsider my ideas.", "expression": "surprised"},
        "neutral": {"line": "He nods slowly. \"That's one way to look at it.\"", "expression": "neutral"},
        "dislikes": {"line": "Someone's throwing a tantrum.", "expression": "annoyed"},
    },
    "worst_bug_story": {
        "loves": {"line": "*GASPS* You are the coolest person I have ever met, why did I never think of that?",
                  "expression": "surprised"},
        "neutral": {"line": "Oh wow, that's amazing. Great..... yep, good.", "expression": "neutral"},
        "dislikes": {"line": "You definitely made it worse.", "expression": "annoyed"},
    },
    "offer_help_real_problem": {
        "loves": {"line": "I have a millenia problem. You are my knight in shining armour.", "expression": "smile"},
        "neutral": {"line": "I think it's a little complex, but thank you for asking.", "expression": "neutral"},
        "dislikes": {"line": "I will contact you if I need more problems created.", "expression": "annoyed"},
    },
    "ask_about_family": {
        "loves": {"line": "*gets up* Come on honey, let me take you to them.", "expression": "smile"},
        "neutral": {"line": "I am not comfortable with the tone of this discussion.", "expression": "worried"},
        "dislikes": {"line": "My father is dead and I will send you to him.", "expression": "annoyed"},
    },
    "vegans": {
        "loves": {"line": "I'd eat a sirloin steak in front of them.", "expression": "laughing"},
        "neutral": {"line": "Never given it much thought.", "expression": "neutral"},
        "dislikes": {"line": "I think they are stupid, but still better than you.", "expression": "annoyed"},
    },
    "sentient_potato": {
        "loves": {"line": "Hold my phone. We have an important client on our hands.", "expression": "laughing"},
        "neutral": {"line": "I've been meaning to ask. Did you go to high school?... Interesting.", "expression": "neutral"},
        "dislikes": {"line": "Do you ever think before you speak? Your confidence is so applauding, buddy.",
                     "expression": "annoyed"},
    },

    # Tier 2
    "ghosts_are_real": {
        "loves": {"line": "I'm not one to shame you for your beliefs, my friend.", "expression": "smile"},
        "neutral": {"line": "Haa, how did I end up in this situation?", "expression": "worried"},
        "dislikes": {"line": "People usually get superstitious when they are about to die.", "expression": "annoyed"},
    },
    "aliens_are_real": {
        "loves": {"line": "I think it's kinda cute that you are into conspiracy theories.", "expression": "smile"},
        "neutral": {"line": "It's really brave of you to say that out loud.", "expression": "neutral"},
        "dislikes": {"line": "Sure, I am seeing one right now.", "expression": "annoyed"},
    },
    "lost_job_to_ai": {
        "loves": {"line": "*Starts crying.* \"I am so sorry.\" *Call someone.* \"I want all our AI data centers "
                          "stopped — NOW.\" *Sniff sniff*",
                  "expression": "sad"},
        "neutral": {"line": "He stares into the distance. \"I take sleeping pills.\"", "expression": "worried"},
        "dislikes": {"line": "After hearing that, I will sleep better.", "expression": "smile"},
    },
    "open_source_beats_closed": {
        "loves": {"line": "Oh really? Let me make a call and see what I can do.", "expression": "surprised"},
        "neutral": {"line": "Whatever floats your boat, I guess.", "expression": "neutral"},
        "dislikes": {"line": "*laughs aggressively* *stops* I am sorry, YOU THINK *laughs again for another hour*",
                     "expression": "laughing"},
    },
    "ask_formula_as_colleague": {
        "loves": {"line": "Do you want to see it?", "expression": "smile"},
        "neutral": {"line": "It's confidential for now. We'll go public soon.", "expression": "neutral"},
        "dislikes": {"line": "I knew it — you nasty person. YOU WANT MY CHIP.", "expression": "annoyed"},
    },
    "free_gpu_deadpan": {
        "loves": {"line": "Oh yea, I have one in my store, let me bring it.", "expression": "smile"},
        "neutral": {"line": "I can, but it will cost you.", "expression": "neutral"},
        "dislikes": {"line": "He snorts. \"Free GPU. Sure. And a free yacht while we're at it.\"", "expression": "annoyed"},
    },
    "government_brain_chips": {
        "loves": {"line": "Oh honey, no. You need to stop believing everything you see on the Internet.",
                  "expression": "laughing"},
        "neutral": {"line": "You certainly have a unique approach to life.", "expression": "neutral"},
        "dislikes": {"line": "No honey, no one would want to hear YOUR THOUGHTS.", "expression": "annoyed"},
    },
    "dog_eat_grandma": {
        "loves": {"line": "Off the record, I hope he would eat those \"journalists\".", "expression": "laughing"},
        "neutral": {"line": "I think I'd rather excuse myself from this conversation.", "expression": "worried"},
        "dislikes": {"line": "I would rather have it eat YOU.", "expression": "annoyed"},
    },
    "rebrand_as_steve": {
        "loves": {"line": "Bro! You've got a real gift for unhinged ideas. I wouldn't put you in charge of anything "
                          "important, though, haha.",
                  "expression": "laughing"},
        "neutral": {"line": "I'd agree with you, but then we'd both be wrong.", "expression": "neutral"},
        "dislikes": {"line": "Wisdom has been chasing you, yet somehow you've always been faster.", "expression": "annoyed"},
    },
    "colonoscopy_doctor": {
        "loves": {"line": "You're weird, but in an adorable puppy kind of way.", "expression": "laughing"},
        "neutral": {"line": "I don't know if I should be horrified or impressed by how brazen you are.",
                    "expression": "surprised"},
        "dislikes": {"line": "*turns red with fury*", "expression": "annoyed"},
    },

    # Tier 3
    "confess_spy": {
        "loves": {"line": "*He hugs you aggressively* I love spies.", "expression": "laughing"},
        "neutral": {"line": "He blinks. \"A spy. Huh.\" He sips his coffee. \"Anyway.\"", "expression": "neutral"},
        "dislikes": {"line": "He waves security. \"If he is not my dinner, I am not having any.\"", "expression": "annoyed"},
    },
    "board_of_directors": {
        "loves": {"line": "Yess. I'll bring it up at the next meeting.", "expression": "smile"},
        "neutral": {"line": "I think your talents would be better suited elsewhere.", "expression": "neutral"},
        "dislikes": {"line": "I am not really a fan of setting my company up for failure.", "expression": "annoyed"},
    },
    "vegan_or_hitler": {
        "loves": {"line": "Between you and me... *looks around cautiously* I'd hit the vegan.", "expression": "embarrassed"},
        "neutral": {"line": "I'd hit the brakes.", "expression": "neutral"},
        "dislikes": {"line": "You need to get yourself checked into a psych ward. Your brain needs to be studied.",
                     "expression": "annoyed"},
    },
    "anti_aging_cream": {
        "loves": {"line": "Yeah, I have been stressed. Thank you for looking out for me.", "expression": "smile"},
        "neutral": {"line": "I'm going to pretend I didn't hear that.", "expression": "neutral"},
        "dislikes": {"line": "*angry huff* Are you calling me old?!", "expression": "annoyed"},
    },
    "fitness_trainer": {
        "loves": {"line": "Thanks for looking out for me, bro!", "expression": "smile"},
        "neutral": {"line": "I appreciate your concern, but there is no need.", "expression": "neutral"},
        "dislikes": {"line": "You need a good whopping.", "expression": "annoyed"},
    },
    "email_interpretive_dance": {
        "loves": {"line": "You'd be a very funny boss.", "expression": "laughing"},
        "neutral": {"line": "I don't think— nevermind, why would I bother?", "expression": "neutral"},
        "dislikes": {"line": "I'd explain it to you, but I left my crayons at home.", "expression": "annoyed"},
    },
}

# What Jensen says when you shift INTO each race (key = race name from races.py).
# Only the lines the PDF highlights in green are used.
SHIFT_LINES = {
    "Hispanic": {"line": "Mama, there's a man in front of me.", "expression": "surprised"},
    "Caucasian": {"line": "Wow, the air suddenly feels dumber.", "expression": "annoyed"},
    "Nigerian": {"line": "So are crocs and zebra tights trendy nowadays?", "expression": "surprised"},
    "Asian": {"line": "I love the energy you're bringing to the room. It's very... unfiltered.", "expression": "smile"},
    "Arab": {"line": "You look good for a man of 50...... you're 32. Ouch.", "expression": "embarrassed"},
    "Hawaiian": {"line": "Huh, you know, you have the face of someone who doesn't read the terms and conditions.",
                 "expression": "neutral"},
}

# Said when you ask for the chip formula. One is picked at random.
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

LOSE_LINES_IN_HIS_OFFICE = [
    {"line": "*Waves security over cutely*", "expression": "smile"},
    {"line": "I think it's time for you to leave. Security, please escort this person out.", "expression": "annoyed"},
    {"line": "Robert, code red. And please bring rainbow sprinkled donuts.", "expression": "neutral"},
    {"line": "HELLO OFFICER, IT'S THIS ONE.", "expression": "annoyed"},
]

LOSE_LINES_ANYWHERE_ELSE = [
    {"line": "Gotta run. Let's set up a meeting for Feb 30th.", "expression": "smile"},
    {"line": "I must go. The city needs me.", "expression": "neutral"},
    {"line": "I have to go. I just remembered I have an important appointment with my bed.", "expression": "neutral"},
    {"line": "Excuse me, I need to wash my ears with holy water after this conversation.", "expression": "annoyed"},
    {"line": "I'm thinking of moving to some place I can never run into you.", "expression": "annoyed"},
]

import random

ACK_TIERS = {
    "fast": [
        "Okay.",
        "Right.",
        "Mm-hm.",
        "Got it."
    ],
    "thinking": [
        "Alright, one moment.",
        "Let me check that.",
        "Okay, give me a second.",
        "Sure, let me think."
    ],
    "clarify": [
        "Just to be sure—",
        "Let me confirm that."
    ]
}

_last_ack = None

def get_ack(tier="fast"):
    global _last_ack
    choices = [a for a in ACK_TIERS[tier] if a != _last_ack]
    ack = random.choice(choices)
    _last_ack = ack
    return ack

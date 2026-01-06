import random
from datetime import datetime

# ====================== GREETING / FIRST-TURN HANDLER ======================

class VoiceAgentGreetings:
    """Fast, predefined greetings and opener responses (NO LLM)"""

    def __init__(self, user_name: str = None):
        self.user_name = user_name
        self.greeting_count = 0

    def _get_time_based_greeting(self) -> str:
        hour = datetime.now().hour
        if 5 <= hour < 12:
            return random.choice(["Good morning", "Morning"])
        elif 12 <= hour < 17:
            return random.choice(["Good afternoon", "Hello"])
        elif 17 <= hour < 22:
            return random.choice(["Good evening", "Evening"])
        else:
            return random.choice(["Hello", "Hi"])

    def get_greeting_response(self, text: str) -> str | None:
        t = text.lower().strip()
        self.greeting_count += 1

        name_part = f", {self.user_name}" if self.user_name else ""
        time_greeting = self._get_time_based_greeting()

        # --- Greeting patterns ---
        if any(w in t for w in ["hi", "hello", "hey", "yo", "hiya", "heya"]):
            responses = [
                f"{time_greeting}{name_part}! How can I help?",
                f"Hey{name_part}! I’m ready when you are.",
                f"Hi{name_part}! What’s on your mind?"
            ]

        elif any(w in t for w in ["how are you", "how you doing", "how're you"]):
            responses = [
                "I’m doing well! How can I help you today?",
                "All good on my end. What can I do for you?",
                "Doing great — what would you like to work on?"
            ]

        elif any(w in t for w in ["what's up", "whats up", "sup", "what are you up to"]):
            responses = [
                "Not much — just here to help. What’s up?",
                "All set and ready. What can I help with?",
                "Standing by. What do you need?"
            ]

        else:
            return None  # ❗ VERY IMPORTANT

        return random.choice(responses)


# ====================== SMALL TALK HANDLER ======================

class SmallTalkHandler:
    """Optional small talk beyond greetings (still NO LLM)"""

    @staticmethod
    def handle(text: str) -> str | None:
        t = text.lower()

        if any(w in t for w in ["weather", "sunny", "rain", "cold", "hot"]):
            return random.choice([
                "Hope the weather’s treating you well.",
                "Weather talk never fails — how is it where you are?",
                "Sounds like a weather kind of day."
            ])

        if any(w in t for w in ["good bot", "nice", "smart", "awesome"]):
            return random.choice([
                "Thanks! Happy to help.",
                "Appreciate that!",
                "Glad to be useful."
            ])

        return None


# ====================== PUBLIC ENTRY POINT ======================

def get_standard_answer(agent, text: str, is_first_turn: bool) -> str | None:
    """
    HARD SHORT-CIRCUIT:
    If this returns a string → speak it and STOP.
    """

    if is_first_turn:
        return agent.get_greeting_response(text)

    # Optional lightweight small talk after first turn
    if len(text.split()) <= 6:
        return SmallTalkHandler.handle(text)

    return None

import time

class DialogueController:
    def __init__(self):
        self.last_user_time = time.time()

    def decide(self, partial_text, pause_ms):
        """
        Returns:
        - ack_tier
        - use_llm (bool)
        - mcp_jewels (list)
        """

        if pause_ms < 200:
            return "fast", False, []

        if len(partial_text.split()) < 3:
            return "fast", False, []

        return "thinking", True, ["memory", "rag"]

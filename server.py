from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time
import threading

from standard_answers import VoiceAgentGreetings, get_standard_answer
from controller import DialogueController
from ack_bank import get_ack
from tts import speak
from llm import call_llm

# ---------------- APP INIT ----------------
app = FastAPI()

# ✅ CORS (MANDATORY FOR BROWSER STT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # OK for local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

controller = DialogueController()
greeting_agent = VoiceAgentGreetings()
is_first_turn = True

# ---------------- DATA MODEL ----------------
class TextInput(BaseModel):
    text: str

# ---------------- API ----------------
@app.post("/process")
def process_text(data: TextInput):
    global is_first_turn

    text = data.text.strip()
    if not text:
        return {"status": "empty"}

    print(f"\n👤 User: {text}")

    # ✅ START TIMER AFTER STT (CORRECT TTFA)
    response_start = time.time()

    # ===== STANDARD ANSWER FAST PATH =====
    standard_reply = get_standard_answer(
        greeting_agent, text, is_first_turn
    )

    if standard_reply:
        speak(standard_reply)
        ttfa = int((time.time() - response_start) * 1000)
        print(f"⏱ TTFA: {ttfa} ms | Path: STANDARD")
        is_first_turn = False
        return {"path": "standard", "ttfa_ms": ttfa}

    is_first_turn = False

    # ===== ACK FIRST =====
    ack_tier, use_llm, mcp = controller.decide(text, pause_ms=0)
    ack = get_ack(ack_tier)
    speak(ack)

    ttfa = int((time.time() - response_start) * 1000)
    print(f"⏱ TTFA: {ttfa} ms | Path: ACK")

    # ===== LLM IN PARALLEL =====
    if use_llm:
        def run_llm():
            answer = call_llm(text, mcp)
            speak(answer)

        threading.Thread(target=run_llm, daemon=True).start()

    return {"path": "ack", "ttfa_ms": ttfa}

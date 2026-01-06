import time
import threading

from mic import record_chunk
from stt import transcribe
from tts import speak
from llm import call_llm
from controller import DialogueController
from ack_bank import get_ack

from standard_answers import VoiceAgentGreetings, get_standard_answer

controller = DialogueController()
greeting_agent = VoiceAgentGreetings()
is_first_turn = True

print("🎤 Speak now (Ctrl+C to stop)")

while True:
    # ================= TURN START =================
    turn_start = time.time()

    audio = record_chunk(duration=1.2)
    text = transcribe(audio)

    if not text:
        continue

    print(f"\n👤 You said: {text}")

    # ================= STANDARD ANSWER LAYER =================
    standard_reply = get_standard_answer(greeting_agent, text, is_first_turn)

    if standard_reply:
        first_audio_time = time.time()
        speak(standard_reply)

        print("📊 LATENCY METRICS")
        print(f"   ⏱ Time-to-First-Audio: {int((first_audio_time - turn_start)*1000)} ms")
        print("   ℹ️  Path: STANDARD ANSWER (LLM bypassed)")

        is_first_turn = False
        continue  # ❗ HARD SHORT-CIRCUIT

    is_first_turn = False

    # ================= ACK + CONTROL =================
    ack_start = time.time()

    ack_tier, use_llm, mcp = controller.decide(text, pause_ms=300)
    ack = get_ack(ack_tier)
    speak(ack)

    first_audio_time = time.time()

    print("📊 LATENCY METRICS")
    print(f"   ⏱ Time-to-First-Audio (ACK): {int((first_audio_time - turn_start)*1000)} ms")

    # ================= LLM (PARALLEL) =================
    if use_llm:
        def run_llm():
            llm_start = time.time()
            answer = call_llm(text, mcp)
            speak(answer)
            llm_end = time.time()

            print(f"   ⏱ LLM Response Latency: {int((llm_end - llm_start)*1000)} ms")
            print(f"   ⏱ Total Turn Latency: {int((llm_end - turn_start)*1000)} ms")

        threading.Thread(target=run_llm, daemon=True).start()
    else:
        total_end = time.time()
        print(f"   ⏱ Total Turn Latency: {int((total_end - turn_start)*1000)} ms")

from faster_whisper import WhisperModel

model = WhisperModel("small", compute_type="int8")

def transcribe(audio):
    segments, _ = model.transcribe(audio, language="en")
    text = ""
    for seg in segments:
        text += seg.text
    return text.strip()

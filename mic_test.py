from mic import record_chunk

print("Recording for 2 seconds… speak now")
audio = record_chunk(duration=2.0)
print("Recording done!")
print("Audio shape:", audio.shape)

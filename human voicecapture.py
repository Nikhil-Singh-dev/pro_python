import pyaudio
import json
from vosk import Model, KaldiRecognizer

# Use absolute path
model_path = r"C:\Users\HP\Documents\python\New folder\vosk-model-en-us-0.22\vosk-model-en-us-0.22"  
model = Model(model_path)  # Load Vosk model

recognizer = KaldiRecognizer(model, 16000)
mic = pyaudio.PyAudio()

stream = mic.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8192)
stream.start_stream()

print("Listening...")

while True:
    data = stream.read(4096)
    if recognizer.AcceptWaveform(data):
        result = json.loads(recognizer.Result())
        print("Detected Speech:", result["text"])



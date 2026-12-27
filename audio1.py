
from pypdf import PdfReader
import pyttsx3

# Step 1: Read PDF
reader = PdfReader("My_Information.pdf")

# Step 2: Extract text
text = ""

for page in reader.pages:
    text += page.extract_text() or ""

print("PDF text extracted successfully!")

# Step 3: Initialize text-to-speech
engine = pyttsx3.init()

# Step 4: Set speech speed
engine.setProperty("rate", 150)

# Step 5: Set volume
engine.setProperty("volume", 1.0)

# Step 6: Generate and save audio
engine.save_to_file(text, "my_audio.mp3")

engine.runAndWait()

print("Audio generated successfully!")

# Step 7: Play audio
import os
os.startfile("my_audio.mp3")

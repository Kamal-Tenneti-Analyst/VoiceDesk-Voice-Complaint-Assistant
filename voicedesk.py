import sys
from faster_whisper import WhisperModel

# Check that you gave a file name
if len(sys.argv) != 2:
    sys.exit("Usage: python voicedesk.py complaint1.wav")

# Load the speech model
model = WhisperModel("base", device="cpu", compute_type="int8")

# Turn the recording into text
segments, info = model.transcribe(sys.argv[1], language="en")
text = " ".join(part.text.strip() for part in segments)

# Stop if nothing was heard
if not text:
    sys.exit("No speech was recognised. Record again.")

# Show the text and save it
print("Transcript:", text)
with open("transcripts.txt", "a", encoding="utf-8") as f:
    f.write(sys.argv[1] + ": " + text + "\n")
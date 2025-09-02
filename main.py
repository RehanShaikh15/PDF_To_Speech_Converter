from PyPDF2 import PdfReader
from elevenlabs import ElevenLabs
from dotenv import load_dotenv
import os

load_dotenv()

reader = PdfReader("example.pdf")
pdf_text = ""
for page in reader.pages:
    pdf_text += page.extract_text() + "\n"

client = ElevenLabs(api_key=os.getenv("ELEVEN_LABS_APIKEY"))

audio = client.text_to_speech.convert(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    model_id="eleven_multilingual_v2",
    output_format="mp3_44100_128",
    text=pdf_text
)

with open("output.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)


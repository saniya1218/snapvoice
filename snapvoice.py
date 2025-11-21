from PIL import Image
import pytesseract
from gtts import gTTS
from playsound import playsound

# SET YOUR PATH HERE
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_path = "sample1.jpg"  # replace with your image name

text = pytesseract.image_to_string(Image.open(image_path))
print("Extracted Text:\n", text)

tts = gTTS(text=text, lang='en')
tts.save("output.mp3")
playsound("output.mp3")
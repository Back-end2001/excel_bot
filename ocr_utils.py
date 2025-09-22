from PIL import Image
import pytesseract

def image_to_text(image_path: str) -> str:
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang="uz+eng")
    return text

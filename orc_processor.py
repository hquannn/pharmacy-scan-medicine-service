import io
import cv2
import numpy as np
from PIL import Image
import pytesseract

def process_img(image_bytes: bytes) -> str:

    #open image and convert to array
    image = Image.open(io.BytesIO(image_bytes))
    image_np = np.array(image)

    #convert to grayscale to reduce noise
    gray = cv2.cvtColor(image_np, cv2.COLOR_BGR2GRAY)

    #làm mượt ảnh
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    #convert to binary img(b&w)
    gray = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31, 2
    )

    #increase resolution
    scale = 2
    gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)

    #remove noise
    kernel = np.ones((1, 1), np.uint8)
    gray = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel)
    gray = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)

    custom_config = r'--oem 3 --psm 6'

    text = pytesseract.image_to_string(gray, lang='eng+vie', config=custom_config)

    return text.strip()


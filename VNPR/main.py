
import cv2
import pytesseract
import re

# Load the image
image = cv2.imread("plate.jpg")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# OCR to extract text
raw_text = pytesseract.image_to_string(gray)

print("Raw OCR Text:", raw_text)

# Regex pattern to match MH12AB1234 format
pattern = r'\b[A-Z]{2}[0-9]{2}[A-Z]{2}[0-9]{4}\b'

# Find matches
matches = re.findall(pattern, raw_text)

if matches:
    print("Detected Plate Number(s):")
    for plate in matches:
        print(plate)
else:
    print("No valid plate number found.")

# Show image (optional)
cv2.imshow("Captured Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

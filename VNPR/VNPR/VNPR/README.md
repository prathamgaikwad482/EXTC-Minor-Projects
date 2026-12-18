
# Vehicle Number Plate Recognition (VNPR)

## Project Overview
Vehicle Number Plate Recognition is a minor
project developed as part of Electronics and
Telecommunication Engineering.

The project uses Python, OpenCV and Tesseract OCR
to extract vehicle registration numbers from
vehicle images.

## Technologies Used
- Python
- OpenCV
- Tesseract OCR
- Regular Expressions

## Working Methodology
1. Load the vehicle image.
2. Convert the image into grayscale.
3. Extract text using Tesseract OCR.
4. Apply regular expressions to identify
   Indian vehicle registration number formats.
5. Display the detected registration number.

## Software Requirements
- Python 3
- OpenCV
- Pytesseract
- Tesseract OCR Engine

## Installation
Install Python dependencies:

pip install -r requirements.txt

Install Tesseract OCR separately.

## Execution
Keep plate.jpg in the same folder as main.py.

Run:

python main.py

## Applications
- Vehicle identification
- Parking management
- Traffic monitoring
- Security and surveillance

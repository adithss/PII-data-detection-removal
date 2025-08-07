'''
This Python script is designed to extract text from images using Optical Character Recognition (OCR) with the 
 Tesseract engine. It processes images to grayscale for improved OCR accuracy and then extracts text content.

- Imports necessary libraries: The script imports OpenCV (cv2) for image processing and pytesseract for OCR.
- Defines a function to extract text: The extract_text_from_image function takes an image file path as input 
 and returns the extracted text.
- Loads the image: The image is loaded from the provided file path using OpenCV.
- Converts the image to grayscale: This step is done to enhance OCR performance.
- Applies Tesseract OCR: The grayscale image is processed by Tesseract to extract text, using Page Segmentation Mode 
 (PSM) 6 for handling uniform blocks of text.
- Returns the extracted text: The function returns the text extracted from the image as a string.
'''

import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"

def extract_text_from_image(image_path) ->str:
    def ocr_image(image):
        # Convert the image to grayscale
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
       
        # Perform OCR using Tesseract
        result = pytesseract.image_to_string(gray_image, config='--psm 6')

        return result
   
    # Load the image
    image = cv2.imread(image_path)
   
    # Perform OCR on the single image
    result = ocr_image(image)
   
    return result


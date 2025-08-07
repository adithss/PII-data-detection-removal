import cv2
import easyocr

def extract_text_from_image(image_path):
    # Load the image
    image = cv2.imread(image_path)

    # Convert the image to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply thresholding to preprocess the image
    _, threshold_image = cv2.threshold(gray_image, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)

    # Find contours in the thresholded image
    contours, _ = cv2.findContours(threshold_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Initialize EasyOCR reader
    reader = easyocr.Reader(['en'])

    # Initialize extracted text
    extracted_text = ""

    # Loop over the contours
    for contour in contours:
        # Get the bounding box of the contour
        x, y, w, h = cv2.boundingRect(contour)

        # Extract the region of interest (ROI) containing the text
        roi = image[y:y+h, x:x+w]

        # Perform OCR on the ROI
        result = reader.readtext(roi)

        # Extract the recognized text from the result
        for detection in result:
            text = detection[1]
            extracted_text += text + " "

    return extracted_text.strip()

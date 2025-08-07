import cv2
import numpy as np
from os.path import dirname, join



import psycopg2
import fitz  # PyMuPDF
from PIL import Image
import io
from dotenv import load_dotenv
import os
from docx import Document
import logging
# Load environment variables from a .env file
load_dotenv('db.env')

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_HOST = os.getenv("DB_HOST")
DB_PASSWORD = os.getenv("DB_PASSWORD")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt
prototxt_path = join(dirname(__file__), "Facial-blur/deploy.prototxt")
# https://raw.githubusercontent.com/opencv/opencv_3rdparty/dnn_samples_face_detector_20180205_fp16/res10_300x300_ssd_iter_140000_fp16.caffemodel
model_path = join(dirname(__file__), "Facial-blur/res10_300x300_ssd_iter_140000_fp16.caffemodel")
# load Caffe model
model = cv2.dnn.readNetFromCaffe(prototxt_path, model_path)
 
def blur(image2):
# read the desired image
    logger.info("blur working")
    #logger.info(image2)
 
   
    image_array = np.frombuffer(image2, np.uint8)
        
        # Decode the image using cv2.imdecode
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
    # get width and height of the image
    h, w = image.shape[:2]
    # gaussian blur kernel size depends on width and height of original image
    kernel_width = (w // 7) | 1
    kernel_height = (h // 7) | 1
    # preprocess the image: resize and performs mean subtraction
    blob = cv2.dnn.blobFromImage(image, 1.0, (300, 300), (104.0, 177.0, 123.0))
    # set the image into the input of the neural network
    model.setInput(blob)
    # perform inference and get the result
    output = np.squeeze(model.forward())
    k=0
    for i in range(0, output.shape[0]):
        confidence = output[i, 2]
        # get the confidence
        # if confidence is above 40%, then blur the bounding box (face)
        if confidence > 0.13:
            # get the surrounding box cordinates and upscale them to original image
            box = output[i, 3:7] * np.array([w, h, w, h])
            # convert to integers
            start_x, start_y, end_x, end_y = box.astype(int)
            # get the face image
            face = image[start_y: end_y, start_x: end_x]
            # apply gaussian blur to this face
            face = cv2.GaussianBlur(face, (kernel_width, kernel_height), 0)
            # put the blurred face into the original image
            image[start_y: end_y, start_x: end_x] = face
            cv2.imwrite('blurred-face.jpg', image)
            k=1
    if k==1:
        return "hello"  
      




def blurring(file_path):
    with open(file_path, 'rb') as file:
        file_data = file.read()
    check=blur(file_data)
    if check is not None:
        logger.info("blurred")
        return "hello"
    else:
        return None
    







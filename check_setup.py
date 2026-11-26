import sys

import cv2
import numpy as np
import streamlit
import shapely

print("Python version  :", sys.version.split()[0])
print("OpenCV version  :", cv2.__version__)
print("NumPy version   :", np.__version__)
print("Streamlit       :", streamlit.__version__)
print("Shapely version :", shapely.__version__)

# Tiny OpenCV test: create a black 100x100 image and draw a white square on it
image = np.zeros((100, 100, 3), dtype=np.uint8)
cv2.rectangle(image, (25, 25), (75, 75), (255, 255, 255), -1)

print("Test image shape:", image.shape)
print("Setup OK! OpenCV can create and draw on images.")
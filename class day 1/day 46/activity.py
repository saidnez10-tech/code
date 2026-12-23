import cv2 
import numpy as np
import matplotlib.pyplot as plt
src = cv2.imread("C:/Users/User/Downloads/karambit-lore_1.webp")
sobel_x = cv2.Sobel(src, cv2.CV_64F, 1, 0, ksize=5)
sobel_y = cv2.Sobel(src, cv2.CV_64F, 0, 1, ksize=5)

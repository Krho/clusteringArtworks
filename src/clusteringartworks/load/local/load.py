import os
import cv2
import numpy as np

from clusteringartworks.params import *

def rgb2gray(rgb):
    return np.dot(rgb[...,:3], [0.2989, 0.5870, 0.1140])

def load_images_to_np(category="cat1"):
    images = []
    names = []
    max_height = 0
    folder = f"img/{category}"
    for filename in os.listdir(folder):
        img = cv2.imread(f"{folder}/{filename}")
        if img is not None:
            images.append(rgb2gray(img))
            names.append(filename)
            max_height = max(img.shape[0], max_height)
    return padding(images, max_height), names

def padding(images, max_height=200):
    left, right = 0, 0
    padded_images = []
    for image in images:
        width = image.shape[0]
        top = (max_height - width) // 2
        bottom = max_height - width - top
        padded = cv2.copyMakeBorder(image, top, bottom, left, right, cv2.BORDER_REFLECT)
        padded_images.append(
            padded.reshape(max_height * IMAGE_WIDTH)
        )
    return padded_images
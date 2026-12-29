import os
import cv2
import numpy as np

from clusteringartworks.params import *

def rgb2gray(rgb):
    return np.dot(rgb[...,:3], [0.2989, 0.5870, 0.1140])

def load_images_to_np(*, category=None, prefix=None):
    images = []
    names = []
    folder = f"img/{category}" if category else "img"
    for filename in os.listdir(folder):
        if prefix and filename[len(prefix):] is not prefix:
            continue 
        img = cv2.imread(f"{folder}/{filename}")
        if img is not None:
            images.append(rgb2gray(img))
            names.append(filename)
    return padding(images), names

def padding(images, *, target_height=300, max_width=IMAGE_WIDTH):
    left, right = 0, 0
    padded_images = []
    for image in images:
        height, width = image.shape[0], image.shape[1]
        if width < max_width:
            left = (max_width - width) // 2
            right = max_width - left - width
        top = max(0, (target_height - height) // 2)
        bottom = max(0, target_height - height - top)
        padded = cv2.copyMakeBorder(image, top, bottom, left, right, cv2.BORDER_REFLECT)
        padded_images.append(
            padded[:target_height, :max_width].reshape(target_height * max_width)
        )
    return padded_images
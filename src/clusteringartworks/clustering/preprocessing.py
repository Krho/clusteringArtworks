import numpy as np
from PIL import Image

from clusteringartworks.params import *
from src.clusteringartworks.load.gather.category import gather_category

def file_to_np(file):
    download_image(file)
    file_name = local_name(file)
    np_array = image_to_np(file_name)
    return file_name, np_array

def local_name(file):
    return f'img/{IMAGE_HEIGHT}-{file.title()}'

def download_image(file):
    local_file = open(local_name(file))
    if not local_file:
        file.download(filename=local_name, url_param=IMAGE_HEIGHT)

def image_to_np( infilename ) :
    img = Image.open( infilename )
    img.load()
    data = np.asarray( img, dtype="int32" )
    return data

def image_to_features(image):
    return image

# TESTS

def load():
    COMMONS.throttle.set_delays(delay=25 * DELAY)
    for image in gather_category(CATEGORY_TEST):
        download_image(image)
    COMMONS.throttle.set_delays(delay=DELAY)


print(image_to_np('img/120px-File:Van Loo - Mme Clairon.jpg'))

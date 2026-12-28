import math
from clusteringartworks.params import *

def gather_category(category_name:str):
    category =pywikibot.Category(COMMONS, f"Category:{category_name}")

    images = []

    for page in category.articles():
        if page.namespace() == FILE_NAMESPACE:
            images.append(page)

    for subcat in category.subcategories():
        subcat_name = subcat.title()
        if not is_artwork(subcat_name):
            images += gather_category(subcat_name)

    return images


def is_artwork(category_name:str):
    category =pywikibot.Category(COMMONS, f"Category:{category_name}")
    return next(category.interwiki(), False)

def download(category_name:str, *, max=1_000_000):
    iter = 0
    category =pywikibot.Category(COMMONS, f"Category:{category_name}")
    for page in category.articles():
        if iter > max:
            break
        if page.namespace() == FILE_NAMESPACE:
                download_image(page)
                iter += 1

def download_image(file):
    local = local_name(file)
    try:
         open(local)
    except:
        file.download(filename=local, url_param=IMAGE_HEIGHT)

download("Files from Google Arts & Culture", max=2000)

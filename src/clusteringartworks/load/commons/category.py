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

def download(category_name:str, *, max=500, offset=None):
    category =pywikibot.Category(COMMONS, f"Category:{category_name}")
    for page in category.articles(
        total=max, 
        namespaces=FILE_NAMESPACE,
        # sortby='timestamp'
        ):
            download_image(page)

def download_image(file):
    local = local_name(file, category="bob")
    file.download(filename=local, url_param=f'{IMAGE_WIDTH}px')

download(
    CATEGORY_TEST
    )
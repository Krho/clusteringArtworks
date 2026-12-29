import pywikibot

DELAY = 0.3

COMMONS = pywikibot.Site('commons', 'commons')
WIKIDATA = pywikibot.Site("wikidata", "wikidata")
WIKIDATA_REPO = WIKIDATA.data_repository()

COMMONS.throttle.set_delays(delay=DELAY)
WIKIDATA.throttle.set_delays(delay=DELAY)

#Commons
FILE_NAMESPACE = ':File:' # 6
CREATOR_NAMESPACE = 100

#Wikidata properties
CATALOG = "P528"
INVENTORY = "P217"
COMMONSCAT = "P373"
IMAGE_PROPERTY = "P18"
DEPICT = "P180"
CREATOR = "P170"

#Images
IMAGE_WIDTH = 180

#TEST
CATEGORY_TEST = 'Paintings by Charles-Amédée-Philippe van Loo'


def local_name(file, *, category=None):
    if category:
        return f'img/{category}/{IMAGE_WIDTH}-{file.title()}'
    else:
        return f'img/{IMAGE_WIDTH}-{file.title()}'

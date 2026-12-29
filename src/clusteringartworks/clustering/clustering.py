import joblib
from sklearn.cluster import DBSCAN
from sklearn.decomposition import PCA

from clusteringartworks.load.local.load import load_images_to_np


def train_pca():
    images, labels = load_images_to_np(category="google")
    print(f'training PCA on {len(images)} images')
    pca = PCA(n_components=150)
    pca.fit(images)
    joblib.dump(pca, f'trained_pca_{len(images)}')

def clustering(images):
    pca = joblib.load(f'trained_pca_1049')
    print(images[0].shape)
    X = pca.transform(images)
    print(X)
    clusters = DBSCAN(min_samples=2).fit(X)
    return clusters.labels_


def main():
    imgs, labels = load_images_to_np(category="bob")
    print(f'Clustering {len(imgs)} images')
    clusters = clustering(imgs)
    print(clusters)

train_pca()
main()
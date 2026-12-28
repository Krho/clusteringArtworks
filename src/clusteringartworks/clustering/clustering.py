from sklearn.cluster import DBSCAN
from sklearn.decomposition import PCA


from clusteringartworks.load.local.load import load_images_to_np


def clustering(images):
    pca = PCA(n_components=int(len(images)/2))
    pca.fit(images)
    X = pca.transform(images)
    print(X)
    clusters = DBSCAN(min_samples=2).fit(X)
    return clusters.labels_


def main():
    imgs, names = load_images_to_np()
    clusters = clustering(imgs)
    print(clusters)
    
main()
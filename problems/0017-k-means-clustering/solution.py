def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    # Your code here

    centroids = initial_centroids.copy()

    for _ in range(max_iterations):

        clusters = [[] for _ in range(k)]

        for point in points:

            distances = []

            for centroid in centroids:
                distance = sum(
                    (point[i] - centroid[i])**2
                    for i in range(len(point))
                )**0.5

                distances.append(distance)
            
            cluster_index = distances.index(min(distances))
            clusters[cluster_index].append(point)
        

        new_centroids = []

        for cluster in clusters:

            if len(cluster) == 0:
                new_centroids.append(centroids[len(new_centroids)])

            else:
                new_centroid = tuple(
                    sum(point[i] for point in cluster) / len(cluster)
                    for i in range(len(cluster[0]))
                )

                new_centroids.append(new_centroid)
            
        if centroids == new_centroids:
            break
        
        centroids = new_centroids
    return[

        tuple(round(value, 4) for value in centroid)

        for centroid in centroids
    ]
   
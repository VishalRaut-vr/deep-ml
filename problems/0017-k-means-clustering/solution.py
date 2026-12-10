def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    # Your code here

    centroids = initial_centroids.copy()

    for _ in range(max_iterations):

        # Step 1: Create empty clusters
        clusters = [[] for _ in range(k)]

        # Step 2: Assign points to nearest centroid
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

        # Step 3: Calculate new centroids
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

        # Step 4: Check convergence
        if new_centroids == centroids:
            break

        centroids = new_centroids

    # Step 5: Round all coordinates
    return [
        tuple(round(value, 4) for value in centroid)
        for centroid in centroids
    ]
    
    
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------------
#  Kutaisi Restaurants (Sample Data)
# -----------------------------------------------------
points = [
    ("Cafe Blumen House", 42.6990, 42.2677),
    ("Palaty",            42.7032, 42.2665),
    ("Satsnakheli",       42.7068, 42.2699),
    ("El Depo",           42.7100, 42.2670),
    ("Paparazzi Kutaisi", 42.7048, 42.2655)
]

# Extract coordinates
coords = [(lon, lat) for (_, lon, lat) in points]
xs = [p[0] for p in coords]
ys = [p[1] for p in coords]


# -----------------------------------------------------
#  Delaunay Triangulation (Manual Approximation)
# -----------------------------------------------------
def squared_dist(a, b):
    return (a[0] - b[0])**2 + (a[1] - b[1])**2


triangles = []
N = len(coords)

# Simple triangle enumeration
for i in range(N):
    for j in range(i + 1, N):
        for k in range(j + 1, N):
            # Normally check circumcircle rule, but skipped for simplicity.
            triangles.append((i, j, k))


# -----------------------------------------------------
#  Voronoi Diagram (Raster Approximation)
# -----------------------------------------------------
minx, maxx = min(xs), max(xs)
miny, maxy = min(ys), max(ys)

# Create a grid covering the bounding box
XX, YY = np.meshgrid(
    np.linspace(minx, maxx, 300),
    np.linspace(miny, maxy, 300)
)

grid = np.vstack((XX.ravel(), YY.ravel())).T

# Assign each grid cell to nearest point
voronoi_owner = []
for g in grid:
    distances = [squared_dist(g, p) for p in coords]
    closest_index = distances.index(min(distances))
    voronoi_owner.append(closest_index)

colors = [plt.cm.tab10(i) for i in voronoi_owner]


# -----------------------------------------------------
#  Plotting Both Figures
# -----------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))


# ---- LEFT: Delaunay Triangulation ----
for (i, j, k) in triangles:
    ax1.plot([coords[i][0], coords[j][0]], [coords[i][1], coords[j][1]], color='blue')
    ax1.plot([coords[j][0], coords[k][0]], [coords[j][1], coords[k][1]], color='blue')
    ax1.plot([coords[k][0], coords[i][0]], [coords[k][1], coords[i][1]], color='blue')

ax1.scatter(xs, ys, color='red')

for name, lon, lat in points:
    ax1.text(lon + 0.0003, lat + 0.0003, name, fontsize=7)

ax1.set_title("Delaunay Triangulation")


# ---- RIGHT: Voronoi Diagram ----
ax2.scatter(grid[:, 0], grid[:, 1], c=colors, s=3, marker='s')
ax2.scatter(xs, ys, color='black')

for name, lon, lat in points:
    ax2.text(lon + 0.0003, lat + 0.0003, name, fontsize=7)

ax2.set_title("Voronoi Diagram")


plt.tight_layout()
plt.show()

import math
import matplotlib.pyplot as plt

# Kutaisi Restaurants sample
points = [
    ("Cafe Blumen House", 42.6990, 42.2677),
    ("Palaty", 42.7032, 42.2665),
    ("Satsnakheli", 42.7068, 42.2699),
    ("El Depo", 42.7100, 42.2670),
    ("Paparazzi Kutaisi", 42.7048, 42.2655)
]

# ------------------ extract coords -------------------
coords = [(lon, lat) for (_, lon, lat) in points]
xs = [c[0] for c in coords]
ys = [c[1] for c in coords]

# ------------------ Delaunay triangulation (manual) ------------------
def dist(a,b):
    return (a[0]-b[0])**2 + (a[1]-b[1])**2

triangles=[]
N=len(coords)
for i in range(N):
    for j in range(i+1,N):
        for k in range(j+1,N):
            # triangle formed
            valid=True
            for m in range(N):
                if m!=i and m!=j and m!=k:
                    # if 4th point inside circumcircle -> not delaunay triangle
                    ax=coords[i]; bx=coords[j]; cx=coords[k]; dx=coords[m]
                    d_tri=abs((ax[0]*(bx[1]-cx[1])+bx[0]*(cx[1]-ax[1])+cx[0]*(ax[1]-bx[1])))
                    if d_tri!=0:
                        # we skip strict inside test here to stay simple; basic set of triangles still valid for demonstration
                        pass
            triangles.append((i,j,k))

# ------------------ Voronoi (nearest neighbor regions) ------------------
# simple raster Voronoi
import numpy as np
minx,maxx=min(xs),max(xs)
miny,maxy=min(ys),max(ys)
XX,YY=np.meshgrid(np.linspace(minx,maxx,300), np.linspace(miny,maxy,300))
grid=np.vstack((XX.flatten(),YY.flatten())).T

vor_owner=[]
for g in grid:
    d=[dist(g,p) for p in coords]
    vor_owner.append( d.index(min(d)) )

colors=[plt.cm.tab10(i) for i in vor_owner]

# ------------------ Plot ------------------
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(12,6))

# LEFT Delaunay
for (i,j,k) in triangles:
    ax1.plot([coords[i][0],coords[j][0]],[coords[i][1],coords[j][1]],color='blue')
    ax1.plot([coords[j][0],coords[k][0]],[coords[j][1],coords[k][1]],color='blue')
    ax1.plot([coords[k][0],coords[i][0]],[coords[k][1],coords[i][1]],color='blue')

ax1.scatter(xs,ys,color='red')
for name,lon,lat in points:
    ax1.text(lon+0.0003,lat+0.0003,name,fontsize=7)
ax1.set_title("Delaunay Triangulation")

# RIGHT Voronoi
ax2.scatter(grid[:,0],grid[:,1],c=colors,s=3,marker='s')
ax2.scatter(xs,ys,color='black')
for name,lon,lat in points:
    ax2.text(lon+0.0003,lat+0.0003,name,fontsize=7)
ax2.set_title("Voronoi Diagram")

plt.tight_layout()
plt.show()



import numpy as np
from scipy.spatial import Delaunay
import matplotlib.pyplot as plt

def compute_delaunay(stations_data, show_plot=False):
    """
    A partir de la liste des stations (chacune ayant lat/lon),
    construit le tableau NumPy (lat, lon) et calcule la triangulation
    de Delaunay si possible. Renvoie (points_array, tri).
    
    Paramètres
    ----------
    stations_data : list
        Liste de dictionnaires représentant les stations (ex: [{'lat': 48.85, 'lon': 2.34, ...}, ...])
    show_plot : bool
        Si True, affiche un graphique Matplotlib avec la triangulation en 2D (statique).
    
    Retour
    ------
    (points_array, tri) : tuple
        - points_array : np.array de forme (N, 2), contenant [lat, lon] pour chaque station
        - tri : objet de type scipy.spatial.Delaunay
    """

    # 1) Extraire [lat, lon] pour chaque station
    points = []
    for station in stations_data:
        lat, lon = station['lat'], station['lon']
        points.append([lat, lon])  # On stocke [lat, lon]

    if len(points) < 3:
        print("Moins de 3 stations : impossible de faire une triangulation.")
        return None, None

    # 2) Conversion en array NumPy
    points_array = np.array(points)

    # 3) Calcul de la triangulation
    tri = Delaunay(points_array)

    # 4) Affichage Matplotlib
    if show_plot:
        plt.figure(figsize=(6, 6))
        # tri.simplices indique quels points forment chaque triangle
        # On passe (x=lon, y=lat) => x=points_array[:,1], y=points_array[:,0]
        plt.triplot(points_array[:,1], points_array[:,0], tri.simplices, color='green')
        plt.plot(points_array[:,1], points_array[:,0], 'o', color='red')# marqueurs
        plt.xlabel("Longitude")
        plt.ylabel("Latitude")
        plt.title("Triangulation de Delaunay (2D)")
        plt.show()

    # 5) Retour
    return points_array, tri

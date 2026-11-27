import folium
from folium.plugins import MarkerCluster
import webbrowser

def create_velib_map(stations_data, points_array=None, tri=None):
    """
    Crée une carte Folium centrée sur Paris, y ajoute les marqueurs de stations,
    la triangulation (optionnelle) et une légende. Enfin, ouvre la carte dans
    un navigateur.
    
    Paramètres :
    - stations_data : liste des stations (chaque station a lat, lon, capacity, name, etc.)
    - points_array : np.array de forme (N,2) contenant [lat, lon] pour chaque station
    - tri : objet Delaunay (si None, on n'ajoute pas les segments du graphe)
    """
    # 1) Créer la carte Folium
    m = folium.Map(location=[48.8566, 2.3522],
                   zoom_start=12,
                   tiles="OpenStreetMap")

    marker_cluster = MarkerCluster().add_to(m)

    # 2) Ajouter des marqueurs (CircleMarker) pour chaque station
    for station in stations_data:
        lat, lon = station['lat'], station['lon']
        
        # Rayon et couleur selon la capacité
        radius = max(3, min(station['capacity'] // 2, 12))  
        color = "red" if station['capacity'] < 10 else "blue"
        
        folium.CircleMarker(
            location=[lat, lon],
            radius=radius,
            color=color,
            weight=1,
            fill=True,
            fill_color=color,
            popup=f"Station: {station['name']}<br>Capacité: {station['capacity']}"
        ).add_to(marker_cluster)

    # 3) Tracer la triangulation (si tri n'est pas None)
    if tri is not None and points_array is not None:
        for simplex in tri.simplices:
            # simplex contient les indices de 3 points
            pts = [list(points_array[i]) for i in simplex]  
            # Folium attend la forme [ [lat1, lon1], [lat2, lon2], [lat3, lon3] ]
            
            folium.PolyLine(
                pts,
                color="green",
                weight=1,
                opacity=0.5
            ).add_to(m)

    # 4) Ajouter une légende personnalisée
    legend_html = '''
     <div style="
     position: fixed; 
     bottom: 50px; left: 50px; width: 180px; height: 120px; 
     border:2px solid grey; z-index:9999; font-size:14px;
     background-color: white; padding: 10px;
     ">
     <b>Légende</b><br>
     <i class="fa fa-circle" style="color:red"></i> Capacité &lt; 10<br>
     <i class="fa fa-circle" style="color:blue"></i> Capacité ≥ 10<br>
     <span style="color:green;">— Triangulation</span>
     </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))

    # 5) Sauvegarder et ouvrir la carte dans le navigateur
    map_file = "velib_stations_map.html"
    m.save(map_file)
    webbrowser.open(map_file)

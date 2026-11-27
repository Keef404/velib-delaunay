import data_loader
import triangulation
import map_display

def main():
    # 1) Charger les données
    filepath = "SAE2.02 - Exploration algorithmique d'un problème\data\station_information.json"
    stations_data = data_loader.load_velib_data(filepath)

    # 2) Calcul de la triangulation
    points_array, tri = triangulation.compute_delaunay(stations_data, show_plot=True)

    # 3) Génération de la carte Folium avec stations + triangulation + légende
    map_display.create_velib_map(stations_data, points_array, tri)

if __name__ == "__main__":
    main()

import json

def load_velib_data(filepath):
    """
    Charge et renvoie la liste des stations à partir
    d'un fichier JSON de Vélib.
    """
    with open(filepath, 'r', encoding='UTF-8') as file:
        velib_data = json.load(file)

    # On suppose que la structure est velib_data["data"]["stations"]
    stations_data = velib_data['data']['stations']
    
    print(f"Nombre total de stations : {len(stations_data)}")
    print("Aperçu des 3 premières stations :", stations_data[:3])
    
    return stations_data

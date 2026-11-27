# Réseau Vélib' : triangulation de Delaunay

Analyse de la répartition des stations Vélib' : chargement des données ouvertes, triangulation de Delaunay et carte interactive.

> **English summary.** Loads Vélib' Métropole open data, computes a Delaunay triangulation of the stations with SciPy and draws an interactive Folium map with clustered markers sized and coloured by capacity. First-year university project.

![Carte des stations](docs/captures/carte-velib.jpg)

La carte produite par le projet place 1 471 stations et trace 2 925 triangles.

## Contexte

SAÉ 2.02 « Exploration algorithmique d'un problème », BUT Informatique 1re année, IUT de Créteil-Vitry (UPEC), 2025.

## Équipe et rôle

Projet réalisé en équipe, dans lequel j'ai tenu un rôle important. J'ai travaillé sur le traitement des données JSON, la triangulation de Delaunay et la cartographie avec Folium.

## Stack

Python, NumPy, SciPy (`scipy.spatial.Delaunay`), Matplotlib, Folium.

## Architecture

| Fichier | Rôle |
|---|---|
| `source/data_loader.py` | lecture du JSON des stations |
| `source/triangulation.py` | triangulation de Delaunay et tracé 2D |
| `source/map_display.py` | carte Folium : marqueurs, arêtes, légende |
| `source/main.py` | enchaînement des étapes |

## Lancement

1. `pip install -r requirements.txt`
2. Téléchargez [station_information.json](https://velib-metropole-opendata.smovengo.cloud/opendata/Velib_Metropole/station_information.json).
3. Le chemin est écrit en dur dans `main.py` (format Windows). Depuis la racine du dépôt, placez le fichier ici : `SAE2.02 - Exploration algorithmique d'un problème\data\station_information.json`
4. `python source/main.py`

Un graphique Matplotlib s'affiche ; après sa fermeture, `velib_stations_map.html` est créé et ouvert dans le navigateur.

## Limites connues

- la latitude et la longitude sont traitées comme un plan, sans projection ;
- chaque triangle est tracé par une ligne ouverte de 3 points : seuls deux côtés sur trois sont dessinés par triangle.

## Données

Vélib' Métropole, données ouvertes. Elles ne sont pas copiées dans ce dépôt. Fond de carte : OpenStreetMap.

## Droits

Projet réalisé en équipe dans le cadre d'une formation, publié avec l'accord des coéquipiers. Aucune licence n'est accordée : les droits restent à ses auteurs. Pour toute réutilisation, contactez-les.

## Contact

Enock KUEVI : enock.kuevi@gmail.com

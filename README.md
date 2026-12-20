# Extraction de Donnees Bibliographique via API (OPEN LIBRARY)
script python permettant d'interroger Lapi publique **Open Library** afin d'extraire ,structurer et netttoyer une selection d'ouvrages technique (recherche ciblee sur "python")et de les exporter dans un fichier exploitable sous Excel.

## Objectifs du projet
L'objectif est d'automatiser la collecte de metadonnees de livres (titre,auteurs,annees de publication,langues) sans passer par du scraping HTML classique ,en exploitant directement les endpoints json de L'API Open Library pour obtenir des donnees rapides et fiables.

## Fonctionnalites cles 
**Requete API parametrees :** Filtrage direct cote' serveur via les parametres "q","limit" et "fields" avec en-tete "Users-Agent" et delai d'attente securiser (timeout).

## Tecnologies utilise'
* **python 3**
* **Requests** (consommation d'Api REST et gestion des reponses HTTP)
* **Module personalisee  "Extraction_web"**(audit qualites:detection des doublons et des valeurs manquantes "None")
* **Modules python natifs ("csv" ,"datetime")** (stricturation,horodatage et exportation compatible Excel en "UTF-8-SIG")
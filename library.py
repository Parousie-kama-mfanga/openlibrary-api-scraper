import requests
import csv
import json
from Extraction_web import(detecter_valeur_manquants,detecter_doublon,detecter_negatifs,
detecter_non_numerique)
from datetime import datetime 
#Enregistre la date et l'heure exactes de lextractions 
date_extraction=datetime.now().strftime("%d /%m%Y/ %H:%M:%S")
#configuration de lurl ,des parametres de recherche et de l'en-tete User-Agent pour lapi open librery
url="https://openlibrary.org/search.json"
params={"q":"python","limit":50,"fields":"title,author_name,first_publish_year,language"
        }
headers={"user-Agent":"Mozilla/5.0"}
reponse=requests.get(url,params=params,headers=headers,timeout=10)
reponse.raise_for_status()
data=reponse.json()
#Extrait la liste des livres contenue sous la cle' "docs"
livre=data.get("docs",[])
liste=[]
#Parcourt chaque livres pour extraire ses informations (None par defaut si une donnee manque)
for livres in livre :
    titre=livres.get("title",None)
    autheur=", ".join(livres.get("author_name",[]))or None
    annee=livres.get("first_publish_year",None)
    langue=", ".join(livres.get("language",[]))or None
#Regroupe les donnee netoyees du livres dans un dictionnaire et l'ajouter a la liste finale
    dictionaire={"Titre":titre,"Autheur":autheur,"Annee":annee,"Langue":langue,"Date":date_extraction}
    liste.append(dictionaire)

champs=["Titre","Autheur","Annee","Langue","Date"]
valeur_absent=detecter_valeur_manquants(liste,champs)
doublon=detecter_doublon(liste,champs)
print("Nombre des valeur manquant:", valeur_absent)
print("Nombres des doublons:", doublon)
#Exporte la liste finale dans un fichier csv 
with open("library.csv","w",encoding="utf-8-sig",newline="") as file:
    rsp=csv.DictWriter(file,fieldnames=champs,delimiter=";")
    rsp.writeheader()
    rsp.writerows(liste)
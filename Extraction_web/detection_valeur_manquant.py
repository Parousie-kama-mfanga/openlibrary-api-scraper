#identifier et comptabiliser les valeurs manquants dans les different champ dune liste de dictionnaire

def detecter_valeur_manquants(liste,champs):
    resultat={}
    for champ in champs:
        compteur=0
        for i in liste :
            if i.get(champ) is None:#verifier si la valeurs du champs est egale a None 
                compteur +=1 #incrementer le compteur lorsque une valeur est detectee
        resultat[champ]=compteur #on enregistre dans le dictionaire le nombre des valeurs manquants pour chaque champ
        
    return resultat            
def detecter_non_numerique(liste,champs):
    compteur=0
    for i in liste:
        x=i.get(champs)
        if isinstance(x,str):
            compteur +=1
    return compteur        
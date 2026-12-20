def detecter_doublon(liste,champs_cle):
    compteur=0
    deja_vus=set() #creation dun ensemble deja_vus
    for i in liste: #parrcour des elements de la liste 
        valeurs=[]
        for champ in champs_cle :
            valeurs.append(i.get(champ)) #recuperation des valeurs correspondant aux champs selectionnes
        cle=tuple(valeurs) #convertion des valeurs en tuple 
        if cle in deja_vus:#verification de lexistance du tuple dans lensemble
            compteur +=1 #comptabilisation des doublons 
        else:
            deja_vus.add(cle)
    return compteur     #retour du nombre total des doublon       




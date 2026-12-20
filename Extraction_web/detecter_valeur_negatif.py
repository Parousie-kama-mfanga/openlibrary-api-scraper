#Detecte et comptabilise les valeurs numeriques negatives dans les champs selectionnee dune liste de dictionaire
#  
def detecter_negatifs(liste,champs):
    compteur=0
    for i in liste:
        x=i.get(champs)#recuperation de la valeur correspondant au champselectionnee
        if isinstance(x,(int,float))and x<0:#verification du type de la valeur(int ou float)
            compteur +=1 #incrementation du compteur lorsque une valeurs negatives est detecter
    return compteur  #retour du nombres total de valeurs
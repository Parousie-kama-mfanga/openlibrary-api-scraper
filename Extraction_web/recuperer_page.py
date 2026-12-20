import time #on importe le module time qui permet dintroduire une temporisation entre les differentes tentatives de recuperation dune page
#    
from.gestion_erreurs import extraction #on importe la fonction extraction gestion_erreurs,afin de recuperer les donnees tout en beneficient
#du mecanisme de gestion des erreurs integre' a cette fonction
def recuperer_pages(url): 
    tentative=0 #initialise un compteur a zero enfin de suivre le nombre de tentatives de recuperation effectue'
    while tentative < 3: #on met en place  une boucle conditionelle qui autorise jusqu'a trois tentative de recuperation le 
        #compteur est incrementer a chaque nouvelle tentative
        tentative +=1
        r=extraction(url) #Execute la fonction extraction avec url fournie,puis verifie si le resultat obtenu est different de
        #None. Si la recuperation reussit,le resultat est imediatement retourner

        if r is not None:
            return r
        if tentative<3: #introduit une pause de deux second avant de renouveler la tentative de recuperation disponible
            time.sleep(2)
    return None #Return None lorsque les trois tentatives de recuperation on echouer       
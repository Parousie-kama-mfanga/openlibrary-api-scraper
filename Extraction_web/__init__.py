#ce fichier permet dorganiser les importation en regroupant les fonctions et modules que nous souhaitons rendre accessible 
 #depuis notre package

from.recuperer_page import recuperer_pages
from.gestion_erreurs import extraction
from.detection_valeur_manquant import detecter_valeur_manquants
from.detection_doublon import detecter_doublon
from.detecter_valeur_negatif import detecter_negatifs
from.afficher_element_numerique import detecter_non_numerique
#ces importations permettent de simplifier lacces aux differents fonctions du package dans nos projets,sans devoir importer chaque module individuellement
#   
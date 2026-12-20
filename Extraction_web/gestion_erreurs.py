#Effectue la recuperation du contenue dune page web tout en assurant la gestion des erreurs liees a la requete HTTP.

import requests
import time
def extraction(url):
    try:
        r=requests.get(url,timeout=5)
        r.raise_for_status()
        r.encoding="utf-8"
        return r.text
    except requests.exceptions.HTTPError as h:
        print("HTTPError:",h)
    except requests.exceptions.ConnectionError as c:
        print("ConnectionError:",c)
    except requests.exceptions.Timeout as t:
        print("TimeoutError:",t)
    except requests.exceptions.RequestException as rq:
        print("oops:",rq)            
        
        

        
        
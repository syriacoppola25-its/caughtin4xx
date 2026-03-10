import requests
import time

BASE = "https://sososisi.isonlab.net"

class Bot:
    def __init__(self, name):
        self.name = name
        self.session = requests.Session() #per poter attaccare più volte allo stesso tempo
        self.codice = None
        self.tempoping = 5

    def autenticazione(self):
        r = self.session.get(f"{BASE}/api/auth", params={"name": self.name})
        dati = r.json()
        codice = dati["code"]
        secondi = dati["pingEverySeconds"]
    
        print(f"Codice: {codice}")
        prossimo_ping = time.time() + secondi 
        return True
        
    def attacco(self):
        r_ping = self.session.get(f"{BASE}/api/ping", params={"code": self.codice, "visibile": "visible"})
        r_botnemici = self.session.get(f"{BASE}/api/players", params={"code": self.codice})

        if r_botnemici.text != "":
            dati = r_botnemici.json()
            lista = dati["players"]

            for l in lista:
                target = l["name"]
                if target != self.nome: #per evitare che il bot si colpisca da solo
                    if l["canBeShot"] == True:
                        self.session.get(self.base + "/api/fire", params={"code": self.codice, "target": target})
                        self.session.get(self.base + "/api/fire", params={"code": self.codice, "target": target})
                        #così colpisce due volte allo stesso tempo
        return True
        
    def run(self):
        if self.autenticazione() == True:
            prossimo_ping = time.time() + self.tempoping
            while True:
                ora = time.time()
                if ora >= prossimo_ping:
                    esito = self.attacco()
                    if esito == False:
                        print("Codice distrutto")
                        break
                    prossimo_ping = prossimo_ping + self.tempoping
                time.sleep(0.001)

while True:
    b = Bot("nome")
    b.run()
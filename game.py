import random

from models.nave import Nave


class Game:

    def __init__(self):
        self.dimensione = 10
        self.navi = []

    def genera_nave(self, nome, lunghezza):

        orientamento = random.choice(["ORIZZONTALE", "VERTICALE"])

        while True:

            if orientamento == "ORIZZONTALE":

                riga = random.randint(0, 9)
                colonna = random.randint(0, 10 - lunghezza)

                posizioni = []

                for i in range(lunghezza):
                    posizioni.append((riga, colonna + i))

            else:

                riga = random.randint(0, 10 - lunghezza)
                colonna = random.randint(0, 9)

                posizioni = []

                for i in range(lunghezza):
                    posizioni.append((riga + i, colonna))

            if self.posizioni_libere(posizioni):

                nave = Nave(
                    nome=nome,
                    lunghezza=lunghezza,
                    posizioni=posizioni
                )

                self.navi.append(nave)

                return nave

    def posizioni_libere(self, nuove_posizioni):

        for nave in self.navi:

            for posizione in nuove_posizioni:

                if posizione in nave.posizioni:
                    return False

        return True
    

    def mostra_griglia(self):

        griglia = []

        for riga in range(self.dimensione):

            nuova_riga = []

            for colonna in range(self.dimensione):

                nuova_riga.append(".")

            griglia.append(nuova_riga)

        for nave in self.navi:

            for riga, colonna in nave.posizioni:

                griglia[riga][colonna] = "N"

        for riga in griglia:

            print(" ".join(riga))
            
    def spara(self, riga, colonna):

        for nave in self.navi:

            if nave.controlla_colpo(riga, colonna):

                if nave.e_affondata():
                    return "AFFONDATO"

                return "COLPITO"

        return "ACQUA"
    
    def partita_vinta(self):

        for nave in self.navi:

            if not nave.e_affondata():
                return False

        return True
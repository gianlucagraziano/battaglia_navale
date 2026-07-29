from pathlib import Path


class Mossa:

    def __init__(self, id_partita, riga, colonna, risultato):
        self.id_partita = id_partita
        self.riga = riga
        self.colonna = colonna
        self.risultato = risultato

    def salva_su_file(self):

        percorso = Path(__file__).parent.parent / "data" / "mosse.txt"

        with open(percorso, "a", encoding="utf-8") as file:
            file.write(
                f"{self.id_partita};"
                f"{self.riga};"
                f"{self.colonna};"
                f"{self.risultato}\n"
            )

        print("Mossa salvata nel file")
class Partita:

    def __init__(self, id_partita):
        self.id_partita = id_partita
        self.stato = "IN_CORSO"

    def mostra_info(self):
        print(
            f"Partita {self.id_partita} - Stato: {self.stato}"
        )
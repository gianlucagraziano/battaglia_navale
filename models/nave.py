class Nave:

    def __init__(self, nome, lunghezza, posizioni):
        self.nome = nome
        self.lunghezza = lunghezza
        self.posizioni = posizioni
        self.colpi_subiti = []

    def controlla_colpo(self, riga, colonna):

        posizione = (riga, colonna)

        if posizione in self.posizioni:

            if posizione not in self.colpi_subiti:
                self.colpi_subiti.append(posizione)

            return True

        return False

    def e_affondata(self):
        return len(self.colpi_subiti) == self.lunghezza
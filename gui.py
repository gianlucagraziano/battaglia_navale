import tkinter as tk
from tkinter import messagebox

from models.mossa import Mossa


class InterfacciaGioco:

    def __init__(self, game, partita):
        self.game = game
        self.partita = partita

        self.finestra = tk.Tk()
        self.finestra.title("Battaglia Navale")

        self.bottoni = {}

        self.crea_griglia()

    def crea_griglia(self):

        for riga in range(10):
            for colonna in range(10):

                bottone = tk.Button(
                    self.finestra,
                    text=" ",
                    width=4,
                    height=2,
                    command=lambda r=riga, c=colonna: self.spara(r, c)
                )

                bottone.grid(
                    row=riga,
                    column=colonna
                )

                self.bottoni[(riga, colonna)] = bottone

    def spara(self, riga, colonna):

        risultato = self.game.spara(riga, colonna)

        print(
            f"Mossa: riga {riga}, "
            f"colonna {colonna}, "
            f"risultato {risultato}"
        )

        mossa = Mossa(
            id_partita=self.partita.id_partita,
            riga=riga,
            colonna=colonna,
            risultato=risultato
        )

        mossa.salva_su_file()

        bottone = self.bottoni[(riga, colonna)]

        if risultato == "ACQUA":
            bottone.config(
                text="O",
                state="disabled"
            )

        elif risultato == "COLPITO":
            bottone.config(
                text="X",
                state="disabled"
            )

        elif risultato == "AFFONDATO":
            bottone.config(
                text="A",
                state="disabled"
            )
            
        if self.game.partita_vinta():

            self.partita.stato = "VINTA"
            
            for bottone in self.bottoni.values():
                bottone.config(state="disabled")

        print("HAI VINTO!")

        tk.messagebox.showinfo(
        "Battaglia Navale",
        "Hai affondato tutte le navi!"
    )

    def avvia(self):
        self.finestra.mainloop()
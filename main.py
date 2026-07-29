from models.partita import Partita
from game import Game
from gui import InterfacciaGioco


partita1 = Partita(1)

game = Game()

game.genera_nave("Portaerei", 4)
game.genera_nave("Incrociatore", 3)
game.genera_nave("Cacciatorpediniere", 2)


interfaccia = InterfacciaGioco(
    game,
    partita1
)

interfaccia.avvia()
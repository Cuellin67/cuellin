#FUNCIONES
from marcoTeorico import MARCOTEORICO
from equipo import Equipo
from distanciamiento import Distanciamiento
from CantidadPersonas import CANTIDAD
from numeroMenu import numeroMenu


while True:
    MARCOTEORICO()
    if numeroMenu == 1:
        Distanciamiento()
    if numeroMenu == 2:
        CANTIDAD()
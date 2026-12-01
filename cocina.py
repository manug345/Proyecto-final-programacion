
from constantes import MAPA_COCINA,TAMANO_CASILLA,SPRITE_SUELO,SUELO,ALTO_TABLERO_COMANDAS, NUM_FILAS, NUM_COLUMNAS
from estacion import Estacion
import pyxel
class Cocina:
    def __init__(self):
        self.__cuadricula=[]
        
        for fila in MAPA_COCINA:
            lista=[]
            for elemento in fila:
                if elemento== SUELO:
                    lista.append(None)
                else:
                    estacion=Estacion(elemento)
                    lista.append(estacion)  
            
            self.__cuadricula.append(lista)            
        
    @property
    def cuadricula(self)->list:
        return self.__cuadricula
    
    def dibujar(self):
        posicion_fila=0
        for fila in self.__cuadricula:
            posicion_columna=0     
            for elemento in fila:
                x= posicion_columna*TAMANO_CASILLA
                y= ALTO_TABLERO_COMANDAS + posicion_fila*TAMANO_CASILLA
                if elemento is None:
                    pyxel.blt(x,y,*SPRITE_SUELO)
                else:
                    elemento.dibujar(x,y)
                posicion_columna=posicion_columna +1          
            posicion_fila=posicion_fila+1 

    def es_suelo(self, x, y) -> bool:
        columna = x // TAMANO_CASILLA
        fila = (y - ALTO_TABLERO_COMANDAS) // TAMANO_CASILLA

        if 0 <= fila < NUM_FILAS and 0 <= columna < NUM_COLUMNAS:
            if self.cuadricula[fila][columna] is None:
                return True
            else:
                return False
        else:
            return False

        
                                
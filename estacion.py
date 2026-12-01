import constantes
import pyxel  

class Estacion:
    def __init__(self,tipo):
       self.tipo=tipo 
    @property
    def tipo(self)->str:
        return self.__tipo
    @property
    def sprite(self)->tuple:
        return constantes.SPRITES_CASILLAS[self.tipo]
        
    @tipo.setter
    def tipo(self, tipo: str):
        if not isinstance(tipo, str):
            raise TypeError("El tipo debe ser un str")
        elif tipo.lower() not in constantes.SPRITES_CASILLAS:
            raise ValueError("Tipo de casilla no válido: " + tipo)
        else:
           self.__tipo = tipo.lower()
                
                
    def dibujar(self,x,y):
        pyxel.blt(x,y,*self.sprite)   
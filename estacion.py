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
    def tipo(self,tipo:str):
        for casilla in constantes.SPRITES_CASILLAS:
            if tipo.lower==casilla.lower:
                self.__tipo=tipo
                
                
    def dibujar(self,x,y):
        pyxel.blt(x,y,*self.sprite)   
from estructuras.nodo import Nodo

class ListaDeportistas:
    def __init__(self):
        self.cabeza = None
        self.total_elementos = 0

    def insertar_final(self, deportista):
        nuevo_nodo = Nodo(deportista)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.sig:
                actual = actual.sig
            actual.sig = nuevo_nodo
        self.total_elementos += 1

    def eliminar(self, id_jugador):
        actual = self.cabeza
        anterior = None
        while actual:
            if actual.info.id == id_jugador:
                if anterior is None:
                    self.cabeza = actual.sig
                else:
                    anterior.sig = actual.sig
                self.total_elementos -= 1
                return True
            anterior = actual
            actual = actual.sig
        return False

    def buscar_por_id(self, id_jugador):
        actual = self.cabeza
        while actual:
            if actual.info.id == id_jugador:
                return actual.info
            actual = actual.sig
        return None

    def a_lista_python(self):
        lista_nativa = []
        actual = self.cabeza
        while actual:
            lista_nativa.append(actual.info)
            actual = actual.sig
        return lista_nativa
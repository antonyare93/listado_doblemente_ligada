# %%
class Aporte():
    def __init__(self, nombre, monto, fecha):
        self.nombre = nombre
        self.monto = monto
        self.fecha = fecha

    def __str__(self):
        return f"Aporte(nombre={self.nombre}, monto={self.monto}, fecha={self.fecha})"

# %%


class Nodo():
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

# %%


class LDLC():
    def __init__(self):
        self.primero = None

    def insertar(self, valor):
        nuevo_nodo = Nodo(valor)
        if not self.primero:
            nuevo_nodo.derecha, nuevo_nodo.izquierda = nuevo_nodo, nuevo_nodo
            self.primero = nuevo_nodo
            return

        if self.primero == self.primero.derecha:
            nuevo_nodo.derecha, nuevo_nodo.izquierda = self.primero, self.primero
            self.primero.izquierda = nuevo_nodo
            self.primero.derecha = nuevo_nodo
            return

        self.primero.derecha = nuevo_nodo
        nuevo_nodo.izquierda = self.primero
        nodoActual = self.primero.izquierda

        while nodoActual.izquierda != self.primero:
            nodoActual = nodoActual.izquierda

        nodoActual.izquierda = nuevo_nodo
        nuevo_nodo.derecha = nodoActual


# %%


def main():
    natillera = LDLC()
    natillera.insertar(Aporte("Tony", 100000, "28/08/2025"))
    natillera.insertar(Aporte("Manu", 200000, "29/08/2025"))
    return natillera


# %%
if __name__ == "__main__":
    main()

# %%

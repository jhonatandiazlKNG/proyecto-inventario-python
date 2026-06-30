# Proyecto Semana 1

class Producto(): # Creamos una clase producto donde podremos meter todas las funciones que necesitemos
    def __init__(self, nombre, precio, stock): #  Por el momento definimos estas variables en la funcion iniciante
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, descuento=10): # Tenemos la segunda funcion que aplicara el descuento, ponemos un descuento fijo por el momento de 10%, y para que 
    # aplique el tema de porcentaje restamos 1 como si fuera una especie de 100 en numero menos el descuento que se hara que esta en porcentaje divido en 100 para volverlo numero natural
        return self.precio * (1 - descuento/100)

    def hay_stock(self):
        return self.stock > 0
    # Funcion simple, definir si hay stock si hay mas de 0

    def actualizar_stock(self, cantidad):# Aqui para actualizar el stock lo que se hara es tener la variable cantidad. Intentar que el resultado sea la suma que habia mas lo que se expandira
        # y devolvernos self.cantidad y si esto no sucede dar como resultado un mensaje de que no recibio nada
        try:
            self.stock = self.stock + cantidad
            return self.stock
        except TypeError:
            return (f"No se recibio ninguna actualizacion del stock")

# Desde aquí todo sin indentación — fuera de la clase
Producto1 = Producto('Laptop', 7500, 10)
Producto2 = Producto('Mouse', 1000, -1)
Producto3 = Producto('Pantalla', 5500, 100)
Producto4 = Producto('RAM', 10000, 0)

Lista_prueba = [Producto1, Producto2, Producto3, Producto4]

for Producto in Lista_prueba:
    if Producto.hay_stock():
        print(Producto.nombre, Producto.aplicar_descuento(15))           






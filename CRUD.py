# CRUD 
"""
Significa:

C → Create (Agregar)
R → Read (Mostrar / Buscar)
U → Update (Actualizar)
D → Delete (Eliminar)

Todo tu sistema gira alrededor de esto.
"""
inventario = [
    {
        "nombre":"manzana",
        "precio":2.5,
        "cantidad":10
    },

    {
        "nombre":"pera",
        "precio":3.0,
        "cantidad":5
    }
]
# C → CreateC → Create
"""
se crea  una funcion que pida el invenatrio osea la lista que tiene los datos, y pidan
los datos de una nueva venta para introducirla a el inventario osea a la lista 
de productos.
"""
def agregar_product(inventario, nombre, precio, cantidad):
    # se crea un nuevo diccionario, donde se ingresa los valores de la nueva venta
    producto = {
        "nombre":nombre,
        "precio":precio,
        "cantidad":cantidad
    }
    # se introducen a la lista inventario
    inventario.append(producto)

# R → Read
# se crea una funcion para mostrar los productos de inventario
def mostrar_inventario(inventario):
    #se valida que la lista inventario no este vacia
    if not invenatrio:
        print("inventario vacio")
        return
    # en el caso de que no este vacia, se recorren todos los productos de la lista por diccionario
    for producto in inventario:
        # de cada producto, mostramos nombre, precio y cantidad.
        print(f"Nombre: {producto["nombre"]}")
        print(f"Precio: {producto["precio"]}")
        print(f"Cantidad: {producto["cantidad"]}")
        print("--------")

# READ → Buscar producto
# se crea una funcion para buscar producto, pidiendo la lista inventario y nombre del producto
def buscar_producto(inventario, nombre):
    # recorremos la lista inventario por diccionario
    for producto in inventario:
        # conparamos todos los nombres de cada producto, hasta encontrar el que coincida con el nombre buscado
        if producto["nombre"] == nombre:
            # si retorna el producto en contrado
            return producto
    # se retorna nada, ya que no se encontro el producto
    return None

# U → Update
"""
para actualizar un producto, creamos una funcion que pida el invenatrio
el nombre, y el valor a actualizar
"""
def actualiar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad =None ):
    # se busca el producto usando al funcion buscar_producto
    producto = buscar_producto(inventario, nombre)
    
    #si se ecuentra el if comienza, pero si buscar producto retorna none, el condicioinal no se cumple.
    if producto:
        if nuevo_precio is not None:
            producto["precio"] = nuevo_precio

            if nueva_cantidad is not None:
                producto["cantidad"] = nueva_cantidad
    else:
        print("Producto no encontrado")            

# D → Delete
# creamos una funcion para eliminar un producto de la lista inventario
#se pide la lista inventario y el nombre del producto a eliminar
def eliminar_producto(inventario, nombre):
    # buscamos el producto
    producto = buscar_producto(inventario, nombre)

    # si el producto se encuentra entramos al condicional
    if producto:
        # eliminamos el producto de la lista inventario
        inventario.remove(producto)
        print("producto eliminado")

    else:
        print("producto no encontrado")

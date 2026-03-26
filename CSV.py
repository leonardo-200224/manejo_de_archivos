# CSV
"""
Es un archivo de texto así:

nombre,precio,cantidad
manzana,2.5,10
pera,3.0,5

Cada fila = un producto
Separado por comas
"""

import csv

def cargar_csv(ruta):
    inventario = []
    errores = 0

    try:
        with open(ruta, mode="r") as archivo:
            reader = csv.reader(archivo)

            encabezado = next(reader)

            if encabezado != ["nombre", "precio", "cantidad"]:
                print("Formato incorrecto")
                return []

            for fila in reader:
                if len(fila) != 3:
                    errores += 1
                    continue

                try:
                    nombre = fila[0]
                    precio = float(fila[1])
                    cantidad = int(fila[2])

                    if precio < 0 or cantidad < 0:
                        errores += 1
                        continue

                    inventario.append({
                        "nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad
                    })

                except ValueError:
                    errores += 1

        print(f"Archivo cargado. Filas inválidas: {errores}")
        return inventario

    except FileNotFoundError:
        print("Archivo no encontrado")
        return []

    except Exception as e:
        print("Error:", e)
        return []
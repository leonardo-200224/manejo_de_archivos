# try / except
"""
ERRORES:
ValueError -> cuando el usuario mete mal datos

"""

# en archivos
# archivo no existe
try:
    archivo= open("datos.csv", "r")
except FileNotFoundError:
    print("El archivo no existe")

# Caso general (error inesperado)
try:
    #algo
except Exception as e:
    print("ocurrio un error:", e)
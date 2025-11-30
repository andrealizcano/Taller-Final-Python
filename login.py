"""¿Por qué el CSV se lee en login.py?

Porque login.py es el archivo responsable del LOGIN.
Y el login necesita los usuarios que están guardados en el CSV.

Es decir:

- El CSV contiene usuarios
-  El login necesita usuarios para validar credenciales
-  Entonces el CSV se lee en login.py"""

import csv # 1. Aqui importo el modulo csv para trabajar conn archivos de este tipo

def load_users(file_path) :  
    """2. Esta función recibe la ruta del archivo CSV (file_path),
       lo abre y carga los usuarios en una lista de diccionarios."""
    
    users = [] #3. Creo una lista vacia donde voy a guardar los usuarios
    
    # 4. Abro el archivo CSV que esta en guardado en mi pc
    with open (file_path, newline = "", encoding='utf-8') as csv_file: 
        """ - with open : abre el archivo y lo cierra automaticamente evitando errores
            - newline="" evita filas en blanco.
            - encoding-"utf-8 para que acepte tildes, ñ y lea bien los caracteres
            """
    # 5. DictReader lee cada fila como un diccionario usando los encabezados del CSV
        reader = csv.DictReader(csv_file)

    # 6. Recorremos cada fila (cada usuario) del archivo
        for row in reader:
            # row será algo como: {"username": "andres", "password": "1234"} devuelve a cada usuario en filas 
            users.append(row)  # 7. Agregamos cada usuario a la lista

    return users  # 8. Devolvemos la lista de usuarios cargados







    
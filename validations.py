#Esta funcion me valida que el usurio y la contraseña sean los mismos que se encuentran en la lista users
def authenticate(username,password,users):
    """
    Valida credenciales de login.
    Recibe:
      - username: texto que escribió el usuario
      - password: texto que escribió el usuario
      - users: lista de diccionarios con usuarios cargados desde el CSV
    Devuelve:
      - True si las credenciales son válidas
      - False si las credenciales son inválidas
    """
   
    #Primero valido que no tenga vacios la digitacion del usuario o contraseña
    if not username or not password:

        #Si username o password estan vacios mostramos un mensaje que lance error 
        print("username and password and password cannot be empty") 

        # Retornamos False porque la autenticación no es válida
        return False
    
    for user in users:
        # user es mi diccionario donde tengo guardado los datos como usuario y contrase;a 

        # Comparamos el username y la password ingresados con los del diccionario
        if user["username"] == username and user["password"] == password:
            # Si ambos coinciden, la autenticación es correcta
            return True

    # Si terminamos el ciclo y no hubo coincidencia, las credenciales son inválidas
    print("Invalid username or password.")
    return False


# Esta función obliga a que el usuario escriba algo, no permite texto vacío
def get_non_empty_input(prompt_message):  #prompt_message = mesnaje de aviso 
    """
    Pide al usuario un texto que no esté vacío.
    Repite la pregunta hasta que el usuario escriba algo válido por eso incluimos la funcion while
    """
    while True:
        # Mostramos el mensaje recibido en prompt_message y leemos lo que escribe el usuario
        value = input(prompt_message).strip()
        # .strip() quita espacios al inicio y al final

        # Si value no está vacío, es válido
        if value:    #value es verdadero cuando NO se encuentra vacio esto es automatico de python toda linea vacia es falsa
            return value  # Devolvemos el texto ingresado

        # Si está vacío, mostramos un mensaje y repetimos el ciclo
        print("This field cannot be empty. Please try again.")



# Esta función valida que la opción del menú esté dentro de un conjunto permitido
def get_menu_option(prompt_message, valid_options):
    """
    Pide una opción de menú y valida que esté dentro de 'valid_options'.
    - prompt_message: texto que se muestra al usuario
    - valid_options: lista de opciones válidas, por ejemplo ["1", "2", "3", "4", "5"]
    """
    while True:
        # Pedimos al usuario que ingrese la opción
        option = input(prompt_message).strip()

        # Si la opción está dentro de la lista de opciones válidas, la retornamos
        if option in valid_options:
            return option

        # Si no está en la lista, mostramos un mensaje de error y repetimos
        print(f"Invalid option. Please enter one of: {', '.join(valid_options)}")


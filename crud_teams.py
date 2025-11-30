teams = []

def create_team(teams):

    name = input("Enter the team name: ").strip().lower() # .strip() quita espacios al inicio y al final del texto

    #Valido si ya existe 
    for team in teams:
        if team["name"].lower() == name.lower():
            print("Thisteam already exists.")
            # Si encontramos uno igual, salimos de la función sin crear el equipo
            return
    
        # Si no se encontró un equipo con ese nombre, creamos un nuevo diccionario
    team = {
        "name": name  # Guardamos el nombre bajo la clave "name"
    }

    # Agregamos el nuevo equipo a la lista 'teams'
    teams.append(team)

    # Confirmamos al usuario que el equipo fue creado
    print(f"Team '{name}' created successfully.")

def list_teams(teams):
    """Muestra en pantalla todos los equipos que hay en la lista 'teams'.
    """
    # Si la lista está vacía, no hay equipos para mostrar
    if len(teams) == 0: #len cuenta todos los elementos de la lista aqui dice que si esta en 0 imprima que no hay equipos registrados aun
        print("There are no teams registered yet.")
        # return termina la función aquí
        return
    
    # Si hay equipos, mostramos un título
    print("\n--- TEAMS LIST ---")
    # Recorremos la lista con enumerate para tener un número de orden
    for index, team in enumerate(teams, start=1):
        # index (indice) empieza en 1 por el parámetro start=1 le doy star 1 porque python empieza a contar por defecto en 0
        # team es cada diccionario de la lista
        print(f"{index}. {team['name']}")
        # Mostramos el número y el nombre del equipo

   
    print("-------------------\n")

def update_team(teams):
    """con ests funcion actalizo el nombre de un equipo que ya existe en la lista"""
    # aqui muestro lo que tengo en la lista ars que el usuario pueda ver los equipos que hay 
    list_teams(teams)

    #Si la lista esta vacia y no hay nada que mostrar
    if len(teams) == 0:  #len recorre los elementos dentro de la lista como un indice
     return
    
    #pido el nombre del equipo que se desea actualizar 
    old_name = input("Enter the name of the team that you want to update: ").strip()

    #recorro la lista de equipos para verificar si el nombre existe 
    for team in teams: 
        if team ["name"].lower() == old_name.lower():
           
            #Si lo encontramos, pedimos el nuevo el nombre 
            new_name = input("Enter the new team name: ").strip()

            #Actualizo el valor de la clave "name" en el diccionario 
            team["name"] = new_name

            #Aviso al usuario que la actualizacion fue exitosa 
            print(f"Team '{old_name}' updated to {new_name}'.")
            return
        #Si termino el ciclo y no entro al if entonces imprimo el sigueinte mensa 
        print("Team not found.")

def delete_team(teams):
        
    # Muestro primero la lista dell equipo 
    list_teams(teams)

    #Si no hay equipo salgo 
    if len(teams) == 0:
        return
    
    name = input("Enter the team to delete: ").strip()

    #recorro la lista con enumerate para tener el indice (posicion) del equipo
    for index, team in enumerate(teams):
        #comparo el nombre guardado con el que escribio el usuario de la lista
        if team["name"].lower() == name.lower():
            #Si coincide uso pop(index) para eliminar el equipo de la ista 
            removed_team =  teams.pop(index) #pop(index) es una funcion de listas que sirve para eliminar y devolvermelo con index elimina la posicion index
            print(f"Team '{removed_team['name']}' deleted successfully.") 
            #  removed_team  es el diccionario que acabamos de sacar de la lista
            
        
       




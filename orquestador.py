#importo las funciones relacionadas con la carga de los usuarios desde login.py
from login import load_users
#importo dede las validaciones la autenticaciones 
from validations import authenticate
# Esta función obliga a que el usuario escriba algo, no permite texto vacío
from validations import get_non_empty_input
#importo las funciones desde el crud de equipos crud_equipos.py
from crud_teams import create_team, list_teams,update_team,delete_team

def main():
    """
    Esta es la función principal del programa EL MAIN.
    Aquí se controla todo el flujo:
    1. Se cargan los usuarios
    2. Se valida el login
    3. Si es válido, se muestra el menú del CRUD de equipos
    """
    print("\n--------- WELCOME ----------")
 


    # 1. Cargo el CSV que está en mi pc el que cree.
    users = load_users("usuarios.csv")

    print("Welcome to the Football Teams Management System")
    print("Please log in to continue.\n")
    print("\n------------------------")


    # 2. Pedir credenciales del log para iniciar sesion con validacion incluida en bucle
    
    while True:
        username = get_non_empty_input("Username: ") #cambio el input normal pir este para que no acepte vacios
        password = get_non_empty_input ("password: ")
        if authenticate(username,password,users): # Validar credenciales usando la funcion authenticate
            print(f"\nLogin successful. Welcome, {username}!")  # Aquí ya seguiría el menú del CRUD...
            break
        else:
            print("username or password incorrect")
            print("\n------------------------")
    
# Esta parte se asegura de que main() solo se ejecute cuando corras este archivo directamente
# Por ejemplo: python orquestador.py
if __name__ == "__main__":
    main()  # Llamo la función main para iniciar el programa


teams=[]  #Creo la lista donde voy a guardar los equipos de fútbol en memoria.
while True :
    #Creo el menu de opciones del CRUD de equipos 

    print("""
        ---------- TEAMS MENU ----------
        1. Create a team
        2. List teams
        3. Update a team
        4. Delete a team
        5. Exit
        """)
    
    option = input ("Enter an option (1-5): ").strip() #Quita espacios al inicio y al final


    if option =="1":
        create_team(teams)

    elif option == "2":
        list_teams(teams)

    elif option == "3":
        update_team(teams)

    elif option == "4":
        delete_team(teams)

    elif option == "5":
        print("Goodbye. Program finished.")
        # Rompo el bucle del menú para terminar el programa
        break

    else:
        # Si el usuario escribe algo diferente de 1 a 5
            print("Invalid option. Please choose a number from 1 to 5.")
            print("\n------------------------")
    
    # Esta parte se asegura de que main solo se ejecute cuando corras este archivo directamente.
# Por ejemplo: python orquestador.py
if __name__ == "__main__":
    main()





    



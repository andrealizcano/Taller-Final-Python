Sistema de Login y Gestión de Equipos de Fútbol (Python)
Ruta Básica – Python
Descripción del Taller
En este taller vas a construir un pequeño sistema en Python que utilice funciones, archivos CSV y un orquestador para controlar el flujo de la aplicación. El objetivo es aplicar todos los conceptos vistos en clase de una manera práctica y organizada.
El proyecto consistirá en:
  CHECK  1. Leer un archivo CSV de usuarios. 
  CHECK  2. Crear un sistema de login que valide el  usuario y la contraseña.
  CHECK  3. Si el login es exitoso, permitir el acceso a un CRUD de equipos de fútbol colombianos.
  CHECK  4. Si el usuario no existe o la contraseña es incorrecta, mostrar un mensaje de error y finalizar la ejecución.
         5. Estructurar el código en módulos separados para fomentar buenas prácticas.

 Objetivos de Aprendizaje
    • Manejar archivos CSV usando Python.
    • Crear y utilizar funciones.
    • Organizar el código en módulos (orquestador + funcionalidades).
    • Implementar un flujo completo de validación y operaciones CRUD.
    • Practicar lógica de programación y modularidad.

 Requisitos del Sistema
1️⃣ Archivo usuarios.csv
Debe contener al menos tres usuarios registrados, con la siguiente estructura:
username,password
andres,1234
maria,abcd
pedro,pass1
2️⃣ Funcionalidades obligatorias
Debes implementar:
CHECK 1. Lectura de usuarios desde el CSV
2. Una función que abra el archivo y cargue los usuarios en memoria.
3.  Validación de login
4. Una función que reciba:
    • usuario ingresado
    • contraseña ingresada
    • lista de usuarios del CSV
Y devuelva si la autenticación es válida.
5. CRUD de Equipos de Fútbol
El sistema debe permitir:
    • Crear equipos
    • Listar equipos
    • Actualizar un equipo existente
    • Eliminar un equipo
Los equipos pueden manejarse en una lista en memoria.
 Orquestador
Un archivo principal que:
    • Controle el flujo del programa
    • Solicite credenciales
    • Valide el login
    • Muestre el menú del CRUD
    • Llame a las funciones correspondientes

 Estructura sugerida del proyecto
login.py
crud_equipos.py
orquestador.py
usuarios.csv
Cada archivo debe contener únicamente las funciones específicas de su responsabilidad.
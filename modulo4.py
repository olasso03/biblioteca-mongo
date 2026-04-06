from pymongo import MongoClient

# ==========================================================
# CONEXION A MONGODB
# ==========================================================
# Asegúrate de tener MongoDB corriendo en tu PC

cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["biblioteca_db"]
coleccion = db["libros"]


# ==========================================================
# AGREGAR LIBRO
# ==========================================================
def agregar_libro():
    print("\n--- AGREGAR LIBRO ---")
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Género: ").strip()
    estado = input("Estado (Leído / No leído): ").strip()

    if not titulo or not autor or not genero or not estado:
        print("Todos los campos son obligatorios.")
        return

    libro = {
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "estado": estado
    }

    coleccion.insert_one(libro)
    print("Libro agregado correctamente.")


# ==========================================================
# VER LIBROS
# ==========================================================
def ver_libros():
    print("\n--- LISTADO DE LIBROS ---")
    libros = coleccion.find()

    contador = 0
    for libro in libros:
        print(f"ID: {libro['_id']} | {libro['titulo']} | {libro['autor']} | {libro['genero']} | {libro['estado']}")
        contador += 1

    if contador == 0:
        print("No hay libros registrados.")


# ==========================================================
# BUSCAR LIBRO
# ==========================================================
def buscar_libro():
    print("\n--- BUSCAR LIBRO ---")
    criterio = input("Buscar por título, autor o género: ").strip()

    query = {
        "$or": [
            {"titulo": {"$regex": criterio, "$options": "i"}},
            {"autor": {"$regex": criterio, "$options": "i"}},
            {"genero": {"$regex": criterio, "$options": "i"}}
        ]
    }

    resultados = coleccion.find(query)

    encontrados = False
    for libro in resultados:
        print(f"ID: {libro['_id']} | {libro['titulo']} | {libro['autor']} | {libro['genero']} | {libro['estado']}")
        encontrados = True

    if not encontrados:
        print("No se encontraron libros.")


# ==========================================================
# ACTUALIZAR LIBRO
# ==========================================================
def actualizar_libro():
    print("\n--- ACTUALIZAR LIBRO ---")
    id_libro = input("ID del libro: ").strip()

    nuevo_titulo = input("Nuevo título: ").strip()
    nuevo_autor = input("Nuevo autor: ").strip()
    nuevo_genero = input("Nuevo género: ").strip()
    nuevo_estado = input("Nuevo estado: ").strip()

    cambios = {}

    if nuevo_titulo:
        cambios["titulo"] = nuevo_titulo
    if nuevo_autor:
        cambios["autor"] = nuevo_autor
    if nuevo_genero:
        cambios["genero"] = nuevo_genero
    if nuevo_estado:
        cambios["estado"] = nuevo_estado

    if not cambios:
        print("No hay cambios.")
        return

    resultado = coleccion.update_one(
        {"_id": id_libro},
        {"$set": cambios}
    )

    if resultado.matched_count:
        print("Libro actualizado.")
    else:
        print("No se encontró el libro.")


# ==========================================================
# ELIMINAR LIBRO
# ==========================================================
def eliminar_libro():
    print("\n--- ELIMINAR LIBRO ---")
    id_libro = input("ID del libro: ").strip()

    resultado = coleccion.delete_one({"_id": id_libro})

    if resultado.deleted_count:
        print("Libro eliminado.")
    else:
        print("No se encontró el libro.")


# ==========================================================
# MENU
# ==========================================================
def menu():
    while True:
        print("\n===== BIBLIOTECA MONGODB =====")
        print("1. Agregar libro")
        print("2. Ver libros")
        print("3. Buscar libro")
        print("4. Actualizar libro")
        print("5. Eliminar libro")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            ver_libros()
        elif opcion == "3":
            buscar_libro()
        elif opcion == "4":
            actualizar_libro()
        elif opcion == "5":
            eliminar_libro()
        elif opcion == "6":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")


# ==========================================================
# MAIN
# ==========================================================
if __name__ == "__main__":
    menu()
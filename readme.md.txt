#  Biblioteca Personal con MongoDB

##  Descripción

Aplicación de línea de comandos desarrollada en Python que permite gestionar una biblioteca personal.
Los datos se almacenan en una base de datos **NoSQL (MongoDB)**, donde cada libro es representado como un documento JSON dentro de una colección.

---

## Funcionalidades

* Agregar libros (título, autor, género, estado)
* Ver listado de libros
* Buscar libros por título, autor o género
* Actualizar información de un libro
* Eliminar libros
* Salir del sistema

---

##  Tecnologías utilizadas

* Python 3
* MongoDB
* pymongo (cliente oficial de MongoDB)

---

##  Instalación

1. Instalar pymongo:

```bash
pip install pymongo
```

2. Asegurarse de que MongoDB esté en ejecución en:

```
mongodb://localhost:27017/
```

---

##  Ejecución

Ejecutar el programa desde la terminal:

```bash
python biblioteca_mongo.py
```

---

##  Estructura de la base de datos

* Base de datos: `biblioteca_db`
* Colección: `libros`

Ejemplo de documento:

```json
{
  "_id": "ObjectId",
  "titulo": "El principito",
  "autor": "Antoine de Saint-Exupéry",
  "genero": "Ficción",
  "estado": "Leído"
}
```

---

##  Diferencias con bases de datos relacionales

* No se utilizan tablas ni SQL
* Se trabaja con documentos JSON
* Mayor flexibilidad en la estructura de datos

---



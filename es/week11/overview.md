# Semana 11: JSON, SQL y PostgreSQL

## Descripción general

¡Te damos la bienvenida a la semana 11! Aprende a trabajar con el formato de datos JSON y a conectar Python con bases de datos PostgreSQL para manejar datos con potencia.

## Mira: JSON y SQL

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week11.html
:width: 100%
:label: week11-animation

**Animación de la semana 11 (1:17).** Convertir texto en datos y hablar con una base de datos de forma segura. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**JSON es texto**

- JSON es un formato de texto que se parece mucho a un diccionario de Python. Las API y los archivos te lo entregan como una cadena.
- text es un str, no un dict, aunque tenga llaves y claves.
- ¿Y qué pasa si lo tratamos como un diccionario?
- Una cadena solo se puede indexar por posición (`text[0]`, `text[1]`, …), no por clave.

**Analízalo**

- `json.loads()` ("load string", cargar cadena) convierte el texto en un diccionario de verdad.
- Ahora book es un dict y 42 es un int, así que las búsquedas y las cuentas funcionan. (`json.dumps()` hace lo contrario: de datos a texto.)

**Consulta una base de datos**

- Ahora una base de datos. library.db ya tiene una tabla books. Un usuario busca un título que contiene un apóstrofo.
- La f-string pega el título directamente en el SQL. Mira las comillas: 'Ender' termina antes de tiempo, y sobra s Game'.
- La base de datos no puede leerlo. Peor aún, un título preparado con mala intención podría reescribir la consulta. Eso es la inyección de SQL.

**Usa marcadores de posición**

- Nunca construyas SQL con f-strings. Pon un marcador ? en el SQL y pasa los valores por separado.
- La base de datos maneja las comillas de forma segura y nos devuelve la fila. Con PostgreSQL y psycopg, el marcador es %s en lugar de ?.

**Idea clave:** JSON es texto hasta que lo analizas. Los valores de SQL van en marcadores, nunca en f-strings. `json.loads()` convierte el texto JSON en diccionarios y listas. Pasa los valores a la consulta por separado (? en sqlite3, %s en psycopg) y la base de datos maneja las comillas de forma segura.
:::

## Objetivos de aprendizaje

- Trabajar con datos JSON en Python
- Leer y escribir archivos JSON
- Convertir entre objetos de Python y JSON
- Conectarte a bases de datos PostgreSQL
- Ejecutar consultas SQL desde Python
- Insertar, actualizar y recuperar datos
- Usar parámetros de forma segura para evitar la inyección de SQL
- Conectarte con SQLAlchemy y llevar los resultados de las consultas a pandas

## Temas

1. **JSON en Python**
   - ¿Qué es JSON?
   - json.loads() y json.dumps()
   - Leer y escribir archivos JSON
   - Trabajar con JSON anidado

2. **Lo básico de PostgreSQL**
   - ¿Qué es PostgreSQL?
   - Instalar psycopg (versión 3)
   - Conectarte a bases de datos
   - Crear tablas

3. **Operaciones de SQL**
   - Consultas SELECT
   - INSERT, UPDATE, DELETE
   - Cláusulas WHERE
   - Parámetros y seguridad

4. **Python + PostgreSQL**
   - Ejecutar consultas
   - Obtener resultados
   - Usar cursores
   - Manejo de transacciones

5. **SQLAlchemy**
   - Motores (*engines*) y URL de conexión
   - Consultas `text()` con marcadores con nombre
   - `read_sql()` y `to_sql()` de pandas

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Tarea 2**: se entrega esta semana
- **Discusión semanal**: participa en el foro


## Lecturas

**Obligatorias (en inglés):**
### JSON
- [Real Python - Working with JSON data](https://realpython.com/python-json/)
- [The Hitchhiker's Guide to Python > JSON](https://docs.python-guide.org/scenarios/json/)
- [W3C > Python JSON](https://www.w3schools.com/python/python_json.asp)
- [The New Stack > Python for Beginners: How to Use JSON in Python](https://thenewstack.io/python-for-beginners-how-to-use-json-in-python/)

### XML
- [Real Python > A Roadmap to XML Parsers in Python](https://realpython.com/python-xml-parser/)
- [The Hitchhiker's Guide to Python > XML Parsing](https://docs.python-guide.org/scenarios/xml/)

### POSTGRESQL
- [FreeCodeCamp > How to Use Postgres in Python](https://www.freecodecamp.org/news/postgresql-in-python/)
- [Psycopg 3 > Basic Module Usage](https://www.psycopg.org/psycopg3/docs/basic/usage.html)
- [PYnative > Python PostgreSQL Tutorial Using Psycopg2](https://pynative.com/python-postgresql-tutorial/) (usa psycopg2, la versión anterior; es casi idéntico)
- [SQLAlchemy 2.1 > Unified Tutorial](https://docs.sqlalchemy.org/en/21/tutorial/)

---

## JSON en Python: guía rápida

### Lo básico de JSON

```python
import json

# De Python a JSON (serializar)
data = {
    "name": "Alice",
    "age": 25,
    "courses": ["Python", "SQL", "Data Science"]
}

json_string = json.dumps(data, indent=2)
print(json_string)

# De JSON a Python (deserializar)
json_data = '{"name": "Bob", "age": 30}'
python_dict = json.loads(json_data)
print(python_dict)
```

### Leer y escribir archivos JSON

```python
import json

# Escribe en un archivo
data = {"students": [{"name": "Alice", "grade": 95}]}
with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

# Lee de un archivo
with open("data.json", "r") as file:
    data = json.load(file)
    print(data)
```

## PostgreSQL con Python

### Instalar psycopg y SQLAlchemy

Ejecuta esto una vez en la terminal de VS Code, con tu entorno de Anaconda activo:

```bash
pip install "psycopg[binary]" sqlalchemy pandas
```

Usamos **psycopg 3**, el controlador actual de PostgreSQL para Python. Su módulo se llama `psycopg`. Muchos tutoriales antiguos usan `psycopg2`, la versión anterior; el código se ve casi igual, pero los proyectos nuevos deben usar psycopg 3.

### Conectarte a la base de datos

```python
import os
import psycopg

# Parámetros de conexión (la contraseña viene de una variable de entorno)
conn = psycopg.connect(
    host="localhost",
    dbname="mydb",
    user="postgres",
    password=os.environ["PGPASSWORD"],
)

# Crea un cursor
cursor = conn.cursor()

# Ejecuta la consulta
cursor.execute("SELECT version();")
version = cursor.fetchone()
print(version)

# Cierra las conexiones
cursor.close()
conn.close()
```

### Una forma mejor: el administrador de contexto

```python
import os
import psycopg

with psycopg.connect(
    host="localhost",
    dbname="mydb",
    user="postgres",
    password=os.environ["PGPASSWORD"],
) as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM students")
        results = cursor.fetchall()
        for row in results:
            print(row)

# Cuando termina el bloque with, psycopg confirma los cambios (o los revierte si hay un error)
# y cierra la conexión por ti.
```

### Filas como diccionarios

```python
from psycopg.rows import dict_row

with psycopg.connect(..., row_factory=dict_row) as conn:
    row = conn.execute("SELECT name, grade FROM students WHERE id = %s", (1,)).fetchone()
    print(row["name"], row["grade"])
```

### Crear tablas

```python
import psycopg

with psycopg.connect(...) as conn:
    with conn.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                age INTEGER,
                grade FLOAT
            )
        """)
        conn.commit()
```

### Insertar datos (de forma segura)

```python
# ¡Usa parámetros para evitar la inyección de SQL!
with psycopg.connect(...) as conn:
    with conn.cursor() as cursor:
        # Inserción individual
        cursor.execute(
            "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)",
            ("Alice", 20, 95.5)
        )
        
        # Varias inserciones
        students = [
            ("Bob", 21, 87.0),
            ("Charlie", 22, 92.5)
        ]
        cursor.executemany(
            "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)",
            students
        )
        
        conn.commit()
```

### Consultar datos

```python
with psycopg.connect(...) as conn:
    with conn.cursor() as cursor:
        # Obtén todas
        cursor.execute("SELECT * FROM students")
        all_students = cursor.fetchall()
        
        # Obtén una
        cursor.execute("SELECT * FROM students WHERE id = %s", (1,))
        student = cursor.fetchone()
        
        # Recorre los resultados
        cursor.execute("SELECT name, grade FROM students WHERE grade > %s", (90,))
        for name, grade in cursor:
            print(f"{name}: {grade}")
```

### Actualizar y eliminar

```python
with psycopg.connect(...) as conn:
    with conn.cursor() as cursor:
        # Actualiza
        cursor.execute(
            "UPDATE students SET grade = %s WHERE name = %s",
            (96.0, "Alice")
        )
        
        # Elimina
        cursor.execute(
            "DELETE FROM students WHERE grade < %s",
            (70,)
        )
        
        conn.commit()
```

### Otra forma: SQLAlchemy

**SQLAlchemy** funciona encima de psycopg. Describes la base de datos una sola vez, como una URL, y el resto de tu código se ve igual tanto si esa base de datos es PostgreSQL como si es SQLite. Además, es lo que pandas espera para `read_sql()` y `to_sql()`.

```python
import os
import pandas as pd
from sqlalchemy import create_engine, text, URL

# una URL describe la base de datos (la contraseña viene de una variable de entorno)
url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=os.environ["PGPASSWORD"],
    host="localhost",
    port=5432,
    database="mydb",
)
engine = create_engine(url)

# lectura: marcadores con nombre (:min_grade) con un diccionario de valores
with engine.connect() as conn:
    result = conn.execute(
        text("SELECT name, grade FROM students WHERE grade > :min_grade"),
        {"min_grade": 90},
    )
    for row in result:
        print(row.name, row.grade)

# escritura: engine.begin() confirma al terminar el bloque, o revierte si hay un error
with engine.begin() as conn:
    conn.execute(
        text("INSERT INTO students (name, age, grade) VALUES (:name, :age, :grade)"),
        {"name": "Dana", "age": 23, "grade": 88.0},
    )

# directo a pandas
df = pd.read_sql(text("SELECT * FROM students"), engine)
print(df.head())

engine.dispose()
```

| | psycopg | SQLAlchemy |
|---|---|---|
| Marcadores | `%s` con una tupla | `:name` con un diccionario |
| Guardar los cambios | `conn.commit()` | `with engine.begin():` |
| Cambiar de base de datos | Solo PostgreSQL | Cambia la URL (p. ej., `sqlite:///library.db`) |
| Con pandas | Funciona, con una advertencia | Lo que esperan `read_sql()`/`to_sql()` |

Para la versión completa y ejecutable con un catálogo de biblioteca, consulta [Conectar Python con PostgreSQL](postgres-python.ipynb).

## Ejemplo práctico: una base de datos de estudiantes

```python
import psycopg
import json

class StudentDatabase:
    def __init__(self, conn_params):
        self.conn_params = conn_params
    
    def add_student(self, name, age, grade):
        with psycopg.connect(**self.conn_params) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)",
                    (name, age, grade)
                )
                conn.commit()
    
    def get_all_students(self):
        with psycopg.connect(**self.conn_params) as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM students ORDER BY name")
                return cursor.fetchall()
    
    def export_to_json(self, filename):
        students = self.get_all_students()
        data = [
            {"id": s[0], "name": s[1], "age": s[2], "grade": s[3]}
            for s in students
        ]
        with open(filename, "w") as file:
            json.dump(data, file, indent=2)

# Úsalo
db = StudentDatabase({
    "host": "localhost",
    "dbname": "school",
    "user": "user",
    "password": "pass"
})

db.add_student("Alice", 20, 95.5)
students = db.get_all_students()
db.export_to_json("students.json")
```

## 🤖 Primero los fundamentos: la IA y esta semana

El código de bases de datos que escribe la IA a menudo construye el SQL con f-strings. Las consultas parametrizadas son la forma de proteger un programa de la inyección de SQL. Los capítulos de esta semana terminan con una **comprobación de IA**.

## Resumen

✅ **JSON**: un formato de datos ligero  
✅ **Módulo json**: analiza y genera JSON  
✅ **PostgreSQL**: una base de datos relacional potente  
✅ **psycopg**: el adaptador de PostgreSQL para Python (versión 3)  
✅ **Parámetros**: ejecución segura de SQL  
✅ **Operaciones CRUD**: crear, leer, actualizar, eliminar  
✅ **SQLAlchemy**: una URL, cualquier base de datos; el puente hacia pandas  

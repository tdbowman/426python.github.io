# Trabajar con archivos en Python

## Abrir y leer archivos

```{tip}
**Ejecuta tú mismo los ejemplos.** Los ejemplos de esta página leen algunos archivos pequeños. Ejecuta esto una vez (en un cuaderno, en Colab o en un archivo `.py`) para crearlos en tu carpeta actual; así cada ejemplo de abajo funciona tal como está escrito.
```

```python
# Crea los archivos de ejemplo que usa esta página
import csv

with open("data.txt", "w") as f:
    f.write("First line of data\nSecond line of data\nThird line of data\n")

with open("story.txt", "w") as f:
    f.write("Once upon a time, a student opened a file.\nThe file was read, and the student was happy.\n")

with open("document.txt", "w") as f:
    f.write("Python makes working with files simple and readable.\n")

with open("server.log", "w") as f:
    f.write("INFO Server started\nERROR Disk almost full\nINFO User logged in\nERROR Connection lost\n")

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Name", "Age"], ["Alice", 20], ["Bob", 21], ["Chen", 19]])

with open("grades.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Name", "Score"], ["Alice", 92], ["Bob", 85], ["Chen", 78]])

print("Sample files created: data.txt, story.txt, document.txt, server.log, students.csv, grades.csv")
```


### La forma básica (no se recomienda)

```python
# Abre el archivo
file = open("data.txt", "r")

# Lee el contenido
content = file.read()
print(content)

# ¡HAY que cerrar el archivo!
file.close()
```

### La mejor forma: la sentencia with

```python
# El archivo se cierra solo al terminar
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# ¡Aquí el archivo ya está cerrado!
```

```{important}
**¡Usa siempre `with open()` para trabajar con archivos!**  
Cierra los archivos automáticamente aunque ocurran errores.
```

## Modos de archivo

| Modo | Significado | ¿Lo crea si no existe? |
|------|---------|---------------------|
| `'r'` | Leer (predeterminado) | No: error si no existe |
| `'w'` | Escribir (¡sobrescribe!) | Sí |
| `'a'` | Agregar al final | Sí |
| `'r+'` | Leer y escribir | No |
| `'w+'` | Escribir y leer | Sí |
| `'b'` | Modo binario | Se combina con otros: 'rb', 'wb' |

## Leer archivos

### read(): el archivo completo como cadena

```python
with open("story.txt", "r") as file:
    content = file.read()
    print(content)
    print(type(content))  # str
```

### readline(): una línea a la vez

```python
with open("data.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print(line1)  # Primera línea
    print(line2)  # Segunda línea
```

### readlines(): todas las líneas como lista

```python
with open("data.txt", "r") as file:
    lines = file.readlines()
    print(type(lines))  # list
    for line in lines:
        print(line.strip())  # Quita el \n
```

### La mejor forma: recorrerlo directamente

```python
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())
```

## Escribir archivos

### Escribir en un archivo

```python
# Escribe (¡sobrescribe el archivo!)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is line 2.\n")
```

### Agregar al final de un archivo

```python
# Agrega (añade al final)
with open("log.txt", "a") as file:
    file.write("New log entry\n")
```

### Escribir varias líneas

```python
lines = [
    "First line\n",
    "Second line\n",
    "Third line\n"
]

with open("output.txt", "w") as file:
    file.writelines(lines)
```

## Archivos CSV

### Leer un CSV

```python
import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)
    
    # Sáltate el encabezado
    header = next(reader)
    
    # Procesa las filas
    for row in reader:
        print(row)  # row es una lista
```

### Escribir un CSV

```python
import csv

students = [
    ["Name", "Age", "Grade"],
    ["Alice", "20", "A"],
    ["Bob", "21", "B"]
]

with open("output.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerows(students)
```

### CSV con diccionarios

```python
import csv

# Lectura
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Name"], row["Age"])

# Escritura
students = [
    {"Name": "Alice", "Age": 20},
    {"Name": "Bob", "Age": 21}
]

with open("output.csv", "w", newline='') as file:
    fieldnames = ["Name", "Age"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)
```

## Manejo de errores

```python
try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("Permission denied!")
```

## Ejemplos prácticos

### Ejemplo 1: contador de palabras

```python
with open("document.txt", "r") as file:
    text = file.read()
    words = text.split()
    print(f"Word count: {len(words)}")
```

### Ejemplo 2: analizador de registros

```python
error_count = 0
with open("server.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            error_count += 1
            print(line.strip())

print(f"\nTotal errors: {error_count}")
```

### Ejemplo 3: informe de calificaciones

```python
# Lee las calificaciones
grades = {}
with open("grades.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)  # Sáltate el encabezado
    for name, score in reader:
        grades[name] = int(score)

# Calcula las estadísticas
average = sum(grades.values()) / len(grades)

# Escribe el informe
with open("report.txt", "w") as file:
    file.write("Grade Report\n")
    file.write("=" * 40 + "\n\n")
    for name, score in grades.items():
        file.write(f"{name}: {score}\n")
    file.write(f"\nAverage: {average:.1f}\n")
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA escribe código para manejar archivos que funciona, a menudo con el modo `"w"` donde hacía falta `"a"`, y sin pensar en la codificación del texto.

**Lo que necesitas saber para revisarlas.** Los modos de archivo (`"r"`, `"w"`, `"a"`), las rutas, `with` y `encoding="utf-8"` para los nombres con acentos.

**Pruébalo.** Pídele a una IA código que registre cada préstamo en un archivo. Ejecútalo dos veces. ¿El primer préstamo sigue en el archivo? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **with open()**: úsalo siempre para que el archivo se cierre solo  
✅ **Modos**: 'r' leer, 'w' escribir (sobrescribe), 'a' agregar al final  
✅ **Lectura**: read(), readline(), readlines(), o recórrelo con un bucle  
✅ **Escritura**: write(), writelines()  
✅ **Módulo csv**: maneja archivos CSV con facilidad  
✅ **Manejo de errores**: usa try/except en las operaciones con archivos  

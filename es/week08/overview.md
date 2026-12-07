# Semana 8: Módulos

## Descripción general

¡Te damos la bienvenida a la semana 8! Los módulos te permiten organizar el código en archivos reutilizables y acceder a la enorme biblioteca estándar de Python. Aprenderás a importar módulos existentes y a crear los tuyos.

## Mira: módulos

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week08.html
:width: 100%
:label: week08-animation

**Animación de la semana 8 (1:01).** Repartir un programa en varios archivos y reutilizar código con import. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Escribe un módulo**

- Cualquier archivo .py puede ser un módulo. Este es fines.py: una tarifa diaria, una multa máxima y una función que calcula la multa por retraso.

**Impórtalo**

- En otro archivo, main.py, import fines carga ese módulo para que podamos usarlo.
- import ejecuta fines.py una vez y guarda todo lo que definió dentro de un objeto módulo llamado fines.
- fines.calculate significa "calculate, de dentro de fines". 6 días × 0.25 = 1.5.
- 60 días serían 15.0, pero `min()` lo limita a MAX_FINE: 10.0.

**Un descuido común**

- Un descuido común: olvidar el nombre del módulo.
- calculate vive dentro de fines, no en main.py, así que Python no lo encuentra por sí solo.

**from … import**

- O importa solo el nombre que necesitas. from fines import calculate te permite llamarla directamente.
- Los mismos resultados. Ahora calculate es un nombre del propio main.py.

**Idea clave:** un módulo es simplemente un archivo .py que puedes importar. Usa module.name para llegar a lo que tiene dentro, o from module import name para traer un solo nombre. Tus propios archivos y la biblioteca estándar de Python (math, datetime, …) funcionan igual.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Comprender qué son los módulos y por qué son útiles
- Importar y usar módulos de la biblioteca estándar de Python
- Usar las distintas sintaxis de importación (import, from...import, as)
- Crear tus propios módulos
- Organizar el código en varios archivos
- Usar las funciones `dir()` y `help()`
- Comprender las rutas de búsqueda de módulos

## Temas

1. **Lo básico de los módulos**
   - ¿Qué son los módulos?
   - ¿Por qué usarlos?
   - La sentencia import

2. **Módulos de la biblioteca estándar**
   - `math`: funciones matemáticas
   - `random`: generación de números aleatorios
   - `datetime`: manejo de fechas y horas
   - `os`: interfaz con el sistema operativo
   - `sys`: parámetros propios del sistema

3. **Variantes de import**
   - `import module`
   - `from module import function`
   - `import module as alias`
   - `from module import *` (¡evítalo!)

4. **Crear tus propios módulos**
   - Escribir un archivo de módulo
   - Usar tus módulos
   - `if __name__ == "__main__":`
   - Buenas prácticas con los módulos

5. **Paquetes**
   - ¿Qué son los paquetes?
   - Estructura de un paquete
   - Los archivos `__init__.py`

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Tarea 2**: análisis de datos con Pandas y NumPy (se asigna esta semana y se entrega en la semana 11)
- **Ejercicio 5**: se entrega esta semana (de la semana 7)
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Speight: capítulo 13
- Mastrodomenico: capítulo 16
   - Repasa los materiales del curso sobre módulos

**Recomendadas:**
- [Documentación de Python: módulos](https://docs.python.org/es/3/tutorial/modules.html)
- [Documentación de Python: biblioteca estándar](https://docs.python.org/es/3/library/)
- [RealPython - Modules/Packages](https://realpython.com/python-modules-packages/) (en inglés)

## Conceptos clave

```{important}
**Los módulos son archivos de Python.** Cualquier archivo `.py` se puede importar como módulo.
Esto te permite organizar programas grandes en piezas manejables.
```

### Por qué importan los módulos

- **Reutilización del código**: escribe una vez, úsalo en todas partes
- **Organización**: divide los programas grandes en archivos
- **Espacios de nombres**: evitan los choques de nombres
- **Biblioteca estándar**: acceso a miles de funciones ya hechas
- **Paquetes de terceros**: usa código de la comunidad

---

¡Empecemos con [Lo básico de los módulos](modules-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

La IA sugiere paquetes para instalar, y algunos no existen. Saber cómo funcionan las importaciones y los paquetes es la forma de comprobarlo antes de instalar. Los capítulos de esta semana terminan con una **comprobación de IA**.


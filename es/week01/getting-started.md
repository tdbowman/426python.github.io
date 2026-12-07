# Primeros pasos con Python

## ¿Qué es programar?

Programar es el proceso de crear instrucciones que una computadora puede ejecutar para realizar tareas específicas. Piénsalo como escribir una receta: das indicaciones paso a paso que la computadora sigue al pie de la letra.

### ¿Por qué aprender Python?

Python es un excelente primer lenguaje de programación porque:

- **Su sintaxis se lee fácilmente**: el código de Python se lee casi como inglés
- **Es versátil**: se usa en desarrollo web, ciencia de datos, IA, automatización y más
- **Es popular**: tiene una comunidad enorme y muchísimos recursos
- **Tiene bibliotecas potentes**: herramientas listas para casi cualquier tarea
- **Abre puertas laborales**: tiene mucha demanda en el mercado de trabajo

```{tip}
Si te gusta resolver acertijos, ¡programar es una habilidad que te permitirá resolver un sinfín de ellos!
```

## Instalar Anaconda

Anaconda es una distribución de Python que incluye todo lo que necesitas para empezar, incluido Jupyter Notebook.

### Pasos de instalación

1. **Descarga Anaconda**
   - Visita [anaconda.com/download](https://www.anaconda.com/download)
   - Elige tu sistema operativo (Windows, macOS o Linux)
   - Descarga la versión de Python 3.x (la más reciente)

2. **Ejecuta el instalador**
   - Haz doble clic en el archivo descargado
   - Sigue el asistente de instalación
   - **Importante**: si te lo pregunta, marca "Add Anaconda to my PATH environment variable"
   - La configuración predeterminada suele estar bien

3. **Comprueba la instalación**
   - Abre Anaconda Navigator (estará entre tus aplicaciones)
   - Deberías ver Jupyter Notebook como una de las opciones

### Solución de problemas

Si tienes problemas:
- Asegúrate de tener suficiente espacio en disco (al menos 3 GB libres)
- Prueba a ejecutar el instalador como administrador (Windows) o con sudo (Mac/Linux)
- Consulta la [documentación de Anaconda](https://docs.anaconda.com/anaconda/install/) (en inglés)

```{note}
**¿No tienes una laptop a mano?** Todos los cuadernos de este libro también funcionan en Google Colab: haz clic en **Open in Colab** al principio de la página de un cuaderno. Usa tu propia instalación de Jupyter para los trabajos calificados, así tus archivos se guardan en tu computadora.
```

## Abrir Jupyter Notebook

Jupyter Notebook es un entorno interactivo donde puedes escribir y ejecutar código de Python, agregar texto explicativo y ver los resultados al instante.

### Iniciar Jupyter

**Método 1: Anaconda Navigator**
1. Abre Anaconda Navigator
2. Haz clic en "Launch" debajo de Jupyter Notebook
3. Tu navegador se abrirá con la interfaz de Jupyter

**Método 2: línea de comandos**
```bash
jupyter notebook
```

### La interfaz de Jupyter

Cuando Jupyter se abra, verás:

- **Explorador de archivos**: para moverte por las carpetas de tu computadora
- **Botón New**: para crear cuadernos nuevos
- **Botón Upload**: para agregar archivos que ya tienes

## Crear tu primer cuaderno

¡Vamos a crear tu primer cuaderno de Jupyter!

### Paso a paso

1. **Haz clic en "New"** arriba a la derecha
2. **Elige "Python 3"** en el menú desplegable
3. **Ponle nombre a tu cuaderno** haciendo clic en "Untitled" en la parte superior

¡Tu cuaderno está listo!

### Las celdas

Los cuadernos de Jupyter contienen **celdas** que pueden ser:

- **Celdas de código**: código de Python que se puede ejecutar
- **Celdas de Markdown**: texto con formato (¡como este libro!)

### Ejecutar tu primer código

En la primera celda, escribe:

```python
print("Hello, World!")
```

Luego:
- Presiona **Shift + Enter** para ejecutar la celda
- O haz clic en el botón "Run" de la barra de herramientas

Deberías ver la salida debajo de la celda:
```
Hello, World!
```

**¡Felicidades!** ¡Acabas de escribir y ejecutar tu primer programa en Python!

## Atajos de teclado

Aprender estos atajos te hará mucho más eficiente:

| Atajo | Acción |
|----------|--------|
| Shift + Enter | Ejecuta la celda y pasa a la siguiente |
| Ctrl + Enter | Ejecuta la celda y se queda en ella |
| Esc | Entra en modo de comandos |
| Enter | Entra en modo de edición |
| A (en modo de comandos) | Inserta una celda arriba |
| B (en modo de comandos) | Inserta una celda abajo |
| M (en modo de comandos) | Convierte la celda en Markdown |
| Y (en modo de comandos) | Convierte la celda en código |
| DD (en modo de comandos) | Elimina la celda |

## Lo básico de Markdown

Markdown te permite dar formato al texto de tus cuadernos. Aquí tienes lo básico:

```markdown
# Heading 1
## Heading 2
### Heading 3

**Bold text**
*Italic text*

- Bullet point 1
- Bullet point 2

1. Numbered item 1
2. Numbered item 2

[Link text](https://example.com)
```

### Recursos de Markdown

- [Markdown Cells in Jupyter](https://jupyter-notebook.readthedocs.io/en/stable/examples/Notebook/Working%20With%20Markdown%20Cells.html) (en inglés)
- [Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet) (en inglés)
- [Markdown Guide](https://www.markdownguide.org/cheat-sheet) (en inglés)

## ¡Pruébalo tú!

```{admonition} Ejercicio de práctica
:class: tip

Crea un cuaderno de Jupyter nuevo y:

1. Agrega una celda de Markdown con el encabezado "Mi primer cuaderno"
2. Agrega una celda de Markdown que explique qué quieres aprender en este curso
3. Agrega una celda de código que imprima tu nombre
4. Agrega una celda de código que calcule 2 + 2 y muestre el resultado
5. Guarda tu cuaderno

No te preocupes si te equivocas: ¡es parte de aprender!
```

## Guardar y organizar cuadernos

### Guardar
- **Guardado automático**: Jupyter guarda solo cada 2 minutos
- **Guardado manual**: haz clic en el ícono de guardar o presiona Ctrl+S (Cmd+S en Mac)
- **Puntos de control**: Jupyter crea puntos de control a los que puedes volver

### Formato de archivo
- Los cuadernos se guardan como archivos `.ipynb`
- Contienen tu código, la salida y el texto en Markdown
- Puedes compartirlos con otras personas o entregarlos como tareas

### Buenas prácticas
- Ponles nombres descriptivos a tus cuadernos
- Organízalos en carpetas por semana o por tema
- Agrega comentarios y Markdown para explicar tu trabajo
- Ejecuta las celdas en orden, de arriba abajo

---

**Siguiente:** aprende sobre [Variables y convenciones de nombres](variables-and-naming.md)

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** Los asistentes de IA están integrados en las herramientas que vas a usar: Gemini en Google Colab, Copilot en VS Code. Pueden escribir una celda completa antes de que termines de teclear.

**Lo que necesitas saber para revisarlas.** Qué es una celda, en qué orden se ejecutan las celdas y que un cuaderno recuerda las variables de las celdas que ejecutaste antes. El código escrito por IA a menudo supone que algo se definió en una celda que nunca ejecutaste.

**Pruébalo.** Pídele a una IA que escriba una celda que imprima tu nombre y la fecha de hoy. Antes de ejecutarla, predice exactamente qué va a imprimir y explica cada línea. (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```


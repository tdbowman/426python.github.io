# Introducción a la programación en Python

```{image} assets/cover.jpg
:alt: Introduction to Programming in Python — INF 426 / LIS 826, Fall 2026
:width: 340px
:align: center
```


**Curso: INF 426 / LIS 826**  
**Profesor: Dr. Timothy D. Bowman**

## ¡Bienvenida y bienvenido!

¡Te damos la bienvenida a Introducción a la programación en Python! Este libro de texto en línea se creó especialmente para estudiantes con poca o ninguna experiencia en programación. Seas estudiante de licenciatura o de posgrado, este recurso te guiará por los fundamentos de la programación en Python, **¡y termina con un emocionante proyecto final de simulación robótica!**

```{admonition} ¡Nuevo: estructura de aprendizaje por bloques!
:class: tip

Este curso está organizado en **4 bloques temáticos** en lugar de temas semanales aislados. Cada bloque se apoya en el anterior y forma un hilo claro que va de los fundamentos a las aplicaciones reales, incluido un **proyecto final de simulación robótica** en el que construyes un robot virtual.
```

---

## 📚 Estructura del curso: 4 bloques

### [Bloque 1: Pensamiento computacional y fundamentos](block01/overview.md)
**Semanas 1-4 | Pregunta central:** *¿Cómo le decimos a una computadora que piense?*

Aprende los fundamentos de la programación: variables, funciones, control de flujo y cómo pensar como programador.

**Temas:** Variables • Tipos de datos • Cadenas • Funciones • Condicionales

### [Bloque 2: Estructuras de datos y cómputo](block02/overview.md)
**Semanas 5-7 | Pregunta central:** *¿Cómo manejan e interpretan la información los programas?*

Trabaja con datos reales usando las potentes estructuras de datos de Python y aprende a procesar información a gran escala.

**Temas:** Bucles • Listas • Tuplas • Diccionarios • **Examen parcial**

### [Bloque 3: Sistemas, API, IA y pensamiento en objetos](block03/overview.md)
**Semanas 8-12 | Pregunta central:** *¿Cómo interactúan los programas con otros sistemas?*

Conéctate a sistemas externos, trabaja con bases de datos y API, y comprende la programación orientada a objetos.

**Temas:** Módulos • Archivos • API • JSON • Bases de datos • POO

### [Bloque 4: Python + robótica (proyecto final)](block04/overview.md) 🤖
**Semanas 13-15 | Pregunta central:** *¿Cómo perciben, deciden y actúan los sistemas de software?*

Construye un robot virtual que navega, toma decisiones y cumple tareas, **¡sin necesidad de hardware físico!**

**Temas:** Diseño orientado a objetos • **Simulación robótica** • Navegación autónoma • Proyecto final

---

## 🎯 Objetivos del curso

Al terminar este curso, podrás:

- **Pensar computacionalmente**: dividir los problemas en pasos lógicos
- **Escribir programas en Python**: desde scripts sencillos hasta sistemas complejos
- **Trabajar con datos**: procesar, analizar y guardar información
- **Integrar sistemas**: conectarte a bases de datos y API
- **Construir sistemas autónomos**: crear un robot virtual que piensa y actúa
- **Depurar y mejorar código**: encontrar y corregir problemas de forma sistemática

---

## ✨ Características principales

### 🌟 Ejercicios interactivos con calificación automática
**¡Se acabó esperar la calificación!** Este libro incluye ejercicios interactivos que:
- ✅ Te dan **retroalimentación inmediata** mientras trabajas
- ✅ **Califican automáticamente** tus respuestas: ves tu puntuación al instante
- ✅ Te permiten **trabajar directamente en el navegador**
- ✅ Se pueden **descargar y entregar** como archivos `.ipynb`
- ✅ No requieren **calificación manual** del profesor

Disponibles en las semanas 1-3, ¡y vienen más!

### 🤖 Simulación robótica (¡sin hardware!)
Aprende conceptos reales de robótica mediante simulación por software:
- Navegación de un robot virtual
- Simulación de sensores
- Algoritmos de toma de decisiones
- Comportamiento autónomo
- Aplicaciones en el mundo real

### 📊 Enfoque en el mundo real
Cada bloque se conecta con aplicaciones prácticas:
- Flujos de procesamiento de datos
- API web y bases de datos
- Sistemas de información
- Automatización e IA

---

## 📖 Cómo usar este libro de texto

### Estructura de cada bloque
Cada bloque tiene:
- **Descripción del bloque**: los temas y preguntas generales
- **Temas semanales**: lecciones y habilidades específicas
- **Tareas**: práctica y proyectos
- **Habilidades progresivas**: cada semana se apoya en la anterior

### Estructura de cada semana
Cada semana incluye:
- **Descripción general**: objetivos de aprendizaje y temas
- **Lecciones**: explicaciones detalladas con ejemplos de código
- **Cuadernos interactivos**: cuadernos de Jupyter con los que puedes experimentar
- **Ejercicios**: problemas de práctica (¡muchos con calificación automática!)

### Ruta de aprendizaje

```
Start → Block 1 → Block 2 → Block 3 → Block 4 → Build Your Robot!
        ↓          ↓          ↓          ↓
     Foundations  Data     Systems   Synthesis
```

---

## 🚀 Lo que necesitas instalar

Antes de empezar el Bloque 1, asegúrate de tener:

1. **Anaconda**: descárgalo e instálalo desde [anaconda.com](https://www.anaconda.com/)
2. **Cuenta de GitHub**: crea una cuenta gratuita en [github.com](https://github.com/)
3. **Materiales del curso**: disponibles en Canvas

---

## 🤖 Primero los fundamentos: Python e IA

Los asistentes de IA ya pueden escribir Python por ti: Gemini en Google Colab, Copilot en VS Code y herramientas de chat como ChatGPT y Claude. Son rápidos, fluidos y a menudo se equivocan de maneras que solo nota quien entiende el código: un bucle que se salta un elemento, un cálculo que pierde un centavo, un método de cadenas que estropea un nombre, una consulta a la base de datos expuesta a la inyección de SQL.

Por eso este libro enseña primero los fundamentos. Tienes que entender la programación para aprovechar al máximo las herramientas de programación con IA, y para saber cuándo no confiar en ellas. Los capítulos terminan con una **comprobación de IA** (*AI check*): qué hacen las herramientas de IA con el tema del capítulo, qué necesitas saber para revisar su trabajo y un breve ejercicio para probar. Consulta la política de uso de IA del curso para saber qué está permitido en los trabajos calificados.

## 🆘 Cómo obtener ayuda

Si necesitas ayuda:

- **Repasa las secciones del libro**: ahí están la mayoría de las respuestas
- **Haz los ejercicios**: la práctica hace al maestro
- **Revisa los foros de discusión**: aprende de tus compañeros
- **Ve a las horas de consulta**: lunes de 2:30 a 3:30 p. m. por Zoom
- **Escribe al profesor**: tbowman@dom.edu

---

## 🎓 Para estudiantes de posgrado (LIS 826)

Los estudiantes de posgrado tienen requisitos adicionales:
- Análisis teórico más profundo
- Proyectos más complejos
- Reflexiones críticas sobre la IA, la ética y la automatización
- Conexiones con la teoría de las ciencias de la información

Busca las secciones **Posgrado (LIS 826)** a lo largo del libro.

---

## 🌟 Lo que hace especial a este curso

**Aprendizaje progresivo:** cada bloque se apoya de forma natural en el anterior  
**Organización temática:** ves cómo se conectan los conceptos  
**Aplicaciones reales:** todo se conecta con un uso práctico  
**Proyecto final:** construyes algo impresionante  
**Sin hardware:** un curso completo de robótica en software  
**Ejercicios con calificación automática:** retroalimentación inmediata, sin esperas  

---

## 🚀 ¿Lista o listo para empezar?

Empieza tu recorrido con el [Bloque 1: Pensamiento computacional y fundamentos](block01/overview.md)

o ve directamente a la [Semana 1: Introducción al curso](week01/overview.md)

---

**¡Aprendamos a programar y a construir algunos robots!** 🤖

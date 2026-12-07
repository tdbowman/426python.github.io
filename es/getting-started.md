# Primeros pasos 📘

*Timothy D. Bowman, Dominican University*

Este es el libro de texto en línea de **INF 426 / LIS 826: Introducción a la
programación en Python** de la Escuela de Estudios de la Información de Dominican
University. Todo lo que necesitas leer para el curso está aquí, gratis y abierto
en tu navegador.

---

## ¿Por qué un libro de texto abierto?

1. **Costo.** Un solo libro de introducción a la programación cuesta entre \$80 y \$150. Ya
   pagas la colegiatura. Pedirte además que compres un libro que en tres años
   estará desactualizado es difícil de justificar cuando el lenguaje es gratuito
   y su documentación es excelente.

2. **Actualidad.** Python cambia. También cambian las bibliotecas, las herramientas
   y los buenos consejos sobre cómo usarlas. Un libro impreso congela lo que era
   cierto el día que se imprimió. Este se edita la misma semana en que algo cambia,
   y siempre ves la versión actual.

3. **Ajuste.** Los libros comerciales se escriben para todo el mundo, lo que
   significa que no se escriben para nadie en particular. Este libro está escrito
   para *ti*: estudiantes de una escuela de información, la mayoría sin experiencia
   en programación, que usarán estas habilidades en catálogos, colecciones,
   conjuntos de datos y sistemas, más que en vender productos de software. Los
   ejemplos lo reflejan.

---

## Cómo se construyó

El libro está escrito en **MyST Markdown** y se construye con **[MyST](https://mystmd.org/)**,
una herramienta de publicación abierta de la comunidad Jupyter. El código fuente
está en un repositorio público de GitHub, y cada cambio vuelve a construir y a
publicar el sitio automáticamente mediante GitHub Actions.

Las páginas que enseñan código son **cuadernos de Jupyter**, no capturas de pantalla
de código. Eso significa que puedes descargar cualquier recorrido guiado, abrirlo en
Jupyter y ejecutarlo tú mismo. Cada ejemplo de código de este libro se ejecutó antes
de publicarse: si aparece aquí, funcionó.

Uso herramientas de IA como parte de mi proceso de redacción y edición, igual que
uso un corrector ortográfico y un buscador. Todo lo que se publica aquí lo he leído,
revisado y corregido yo, y sigo siendo responsable de todo. Lo menciono porque te
pido que seas transparente sobre tu propio uso de la IA, y esa regla debe valer en
ambas direcciones.

---

## Lo que necesitas antes de la semana 1

Instala esto antes de nuestra primera sesión. Las tres herramientas son gratuitas y
funcionan en Windows, macOS y Linux.

| Herramienta | Para qué sirve | Dónde |
|---|---|---|
| **Anaconda Distribution** | Python y Jupyter Notebook en un solo instalador | [anaconda.com](https://www.anaconda.com/) |
| **Visual Studio Code** | Un editor de código de verdad para cuando los cuadernos no basten | [code.visualstudio.com](https://code.visualstudio.com/) |
| **Cuenta de GitHub** | Donde guardarás y compartirás tu código | [github.com](https://github.com/) |

No necesitas una computadora potente. Cualquier laptop que ejecute un navegador
web sin problemas puede ejecutar todo lo de este curso.

### Dos formas de ejecutar el código

Todos los cuadernos de este libro funcionan en dos lugares:

1. **En tu propia computadora**, en Jupyter Notebook (de Anaconda) o en VS Code. Aquí harás tus ejercicios y tareas, y aquí se conservan tus archivos y bases de datos de una sesión a otra.
2. **En Google Colab**, en tu navegador y sin instalar nada. Haz clic en **Open in Colab** al principio de cualquier cuaderno e inicia sesión con una cuenta de Google. Sirve para practicar en una computadora de la biblioteca o del laboratorio. Las sesiones de Colab son temporales, así que descarga tu trabajo (*File → Download → Download .ipynb*) antes de cerrar la pestaña.

Los ejemplos de código de las páginas de lectura también funcionan en ambos lugares: copia un bloque de código en una celda de un cuaderno y ejecútalo.

```{tip}
Instala todo con tiempo y abre Jupyter una vez antes de la semana 1, solo para
confirmar que arranca. Los problemas de instalación se resuelven mucho mejor un
martes tranquilo que quince minutos antes de clase.
```

---

## Cómo leer este libro

El curso está organizado en **cuatro bloques temáticos** en lugar de quince temas
semanales sueltos. Cada bloque responde una pregunta, y cada uno se apoya en el
anterior:

| Bloque | Semanas | Pregunta central |
|---|---|---|
| [Bloque 1](block01/overview.md): Pensamiento computacional y fundamentos | 1–4 | ¿Cómo le decimos a una computadora que piense? |
| [Bloque 2](block02/overview.md): Estructuras de datos y cómputo con sentido | 5–7 | ¿Cómo manejan e interpretan la información los programas? |
| [Bloque 3](block03/overview.md): Sistemas, API, IA y pensamiento en objetos | 8–12 | ¿Cómo interactúan los programas con otros sistemas? |
| [Bloque 4](block04/overview.md): Python + robótica, proyecto final | 13–15 | ¿Cómo perciben, deciden y actúan los sistemas de software? |

Dentro de cada semana normalmente encontrarás:

- una **descripción general**: objetivos, temas, lecturas y una guía de referencia rápida
- una o más **páginas de lección**: los conceptos, explicados con ejemplos resueltos
- un **cuaderno de recorrido guiado**: un programa pequeño construido paso a paso, que
  puedes ejecutar y modificar
- **ejercicios**, algunos de los cuales se califican solos en el navegador

Lee primero la descripción general, luego la lección y después ejecuta el recorrido
guiado. En los recorridos es donde el material deja de ser abstracto.

```{important}
**Escribe el código. No lo copies y pegues, ni lo pegues desde una IA.**
La memoria muscular de escribir `for item in collection:` cien veces es una parte
real de aprender a programar, y saltártela es la forma más segura de llegar a la
semana 8 sintiéndote perdido.
```

---

## Un documento vivo

Edito este libro durante el semestre. Si encuentras un error (un enlace roto, código
que no funciona, una explicación que no se entiende), dímelo. De verdad es útil, y
corregirlo ayuda a todos los que vienen después de ti.

Cuando este libro y una fuente primaria no coincidan, **gana la fuente primaria**. La
[documentación oficial de Python](https://docs.python.org/3/) es la autoridad sobre
lo que hace Python; yo solo soy la autoridad sobre lo que hacemos este semestre.

---

## Relación con Canvas

Tres lugares, tres funciones. Tenerlos claros te ahorrará muchas confusiones:

- **Este libro** es el *contenido*: lecciones, ejemplos, recorridos guiados, material
  de referencia. A propósito no tiene fechas de entrega, para que no se desactualice.
- **Canvas** es la *autoridad en la logística*: fechas de entrega, entregas,
  calificaciones, anuncios y el foro de discusión. Si una fecha de aquí no coincide
  con una fecha de Canvas, **Canvas tiene la razón**.
- **Tu propia computadora** es donde de verdad ocurre el trabajo: cuadernos que
  descargaste, código que escribiste, proyectos que construiste. Haz copias de
  seguridad; para eso está GitHub.

---

## Una última cosa

Vas a pasar buena parte de este semestre atascado. Eso no significa que seas malo
para esto; programar *es* eso. Los profesionales pasan atascados casi todo el día.
La diferencia es que aprendieron a leer el mensaje de error, probar algo pequeño y
pedir ayuda a tiempo.

Las horas de consulta existen justo para esto. Úsalas en la semana 3, no en la semana 13.

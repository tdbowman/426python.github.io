# Cierre 🎓

Empezaste este semestre con una celda de Jupyter en blanco y, en la mayoría de los casos, sin idea
de qué poner en ella. Lo terminas habiendo construido un robot autónomo.

Vale la pena detenerse en eso un momento antes de cerrar la pestaña.

---

## Lo que de verdad aprendiste

No la versión del programa del curso, sino la versión honesta, bloque por bloque.

### Bloque 1: aprendiste a pensar en pasos

Variables, tipos, cadenas, condicionales, funciones. Pero debajo de la sintaxis,
la verdadera habilidad fue la **descomposición**: tomar una tarea descrita en una sola oración
y dividirla en pasos que una máquina puede seguir. Esa habilidad se transfiere a
trabajos que no tienen nada que ver con Python.

También aprendiste que un `SyntaxError` en la línea 12 suele significar que el problema está en
la línea 11.

### Bloque 2: aprendiste a trabajar con datos a gran escala

Con los bucles dejaste de hacer las cosas una vez y empezaste a hacerlas mil
veces. Las listas, las tuplas y los diccionarios te dieron dónde guardar los resultados.
El patrón de conteo

```python
counts[key] = counts.get(key, 0) + 1
```

son cuatro líneas que usarás durante el resto de tu carrera.

### Bloque 3: aprendiste que los programas no viven solos

Los módulos te permiten organizar el código en varios archivos. Los archivos y los CSV permiten que tus programas
recuerden cosas después de terminar. Las API les permiten alcanzar datos que no creaste.
JSON y SQL te dieron dos formas de guardar estructura. Y la programación
orientada a objetos te dio una forma de mantener los datos y las reglas sobre esos datos en un solo
lugar.

Este es el bloque en el que "escribir un script" se convirtió en "construir un sistema".

### Bloque 4: construiste algo que actúa por sí solo

Un mundo de cuadrícula, un robot, sensores y un bucle de percibir, pensar y actuar. Tu robot percibe
su entorno, sopesa sus opciones, elige, avanza y registra por qué. Cada una de
sus piezas vino de un bloque anterior.

Ese es el sentido de todo el recorrido: el proyecto final no era material nuevo. Era
todo lo que ya sabías, apuntando a un solo problema.

---

## Una autoevaluación

No es un examen. Solo un inventario honesto. ¿Puedes, sin buscar nada:

- Explicar la diferencia entre `=` y `==`?
- Escribir un bucle `for` que sume una lista de números?
- Decir qué devuelve (`return`) una función que solo hace `print`?
- Mirar `{"Dune": 42}` y `["Dune", 42]` y decir cuál es cuál, y cuándo
  querrías cada uno?
- Leer un traceback y encontrar la línea que de verdad falló?
- Escribir una clase con un `__init__` y un método?
- Explicarle a alguien que no programa qué es una API?

Si algunas de esas te hacen dudar, es normal y tiene arreglo. La semana correspondiente
sigue aquí, y también los cuadernos de los recorridos guiados.

```{tip}
La forma más rápida de saber lo que de verdad sabes: abre un cuaderno en blanco e intenta
reconstruir de memoria uno de los recorridos guiados. Lo que puedes reconstruir es tuyo.
Lo que no, solo lo has leído.
```

---

## Hacia dónde ir ahora

La programación es un país grande y tú has recorrido un camino a través de él. Algunas
direcciones que vale la pena considerar, según lo que quieras hacer:

### Si te gustó trabajar con datos

**Siguiente:** pandas a fondo y luego una biblioteca de visualización.
La tarea 2 te dio una probada. Dominar pandas de verdad es una de las habilidades con salida laboral
más directa en el trabajo con información: análisis de colecciones, estadísticas de uso,
informes institucionales.

Empieza con las [guías de introducción de pandas](https://pandas.pydata.org/docs/getting_started/index.html) (en inglés),
y luego [seaborn](https://seaborn.pydata.org/) (en inglés) para las gráficas.

### Si te gustó el trabajo con sistemas y API

**Siguiente:** más API y luego una pequeña aplicación web.
Mira Flask o FastAPI: ambos te permiten pasar de "mi programa consume una API" a
"mi programa *es* una API". Desde ahí, la automatización: scripts que se ejecutan según un horario
y hacen por ti las partes aburridas de un trabajo.

### Si te gustó el proyecto final de robótica

**Siguiente:** simulación con física real, o hardware de verdad.
[Webots](https://cyberbotics.com/) (en inglés) te da un simulador completo con una API de Python.
O gasta \$40 en una Raspberry Pi y un par de sensores: todo lo que aprendiste
sobre el bucle de percibir, pensar y actuar se aplica directamente.

### Si estás en un programa de ciencias de la información

**Siguiente:** apunta Python a los sistemas con los que ya trabajas.
Registros MARC, recolección con OAI-PMH, API de repositorios institucionales, comprobación de enlaces,
limpieza de metadatos a gran escala. Gran parte del trabajo bibliotecario es repetitivo justo de la
forma en que las computadoras lo hacen bien. `pymarc` es un buen primer paso.

---

## Conserva tu código

Tus cuadernos valen más que la calificación que llevan.

1. **Súbelos a GitHub.** Creaste una cuenta en la semana 1. Un repositorio público con
   tus trabajos del curso es algo perfectamente respetable para mostrarle a un empleador.
2. **Escribe un README.** Un párrafo por proyecto: qué hace, cómo ejecutarlo,
   qué cambiarías. Tu yo del futuro no lo va a recordar.
3. **Guarda el proyecto final donde se pueda encontrar.** Es lo más sustancial que
   construiste, y demuestra a la vez la POO, el flujo de control, las estructuras de datos y
   la documentación.

---

## Cómo seguir aprendiendo

La respuesta honesta es: construye cosas que de verdad quieras que existan. Los tutoriales te enseñan
sintaxis; los proyectos te enseñan a programar. El hueco entre los dos es donde
la mayoría de la gente se estanca, y la única forma de cruzarlo es elegir algo pequeño,
útil para ti y un poco por encima de tu nivel, y terminarlo.

Algunos hábitos que vale la pena conservar:

- **Lee el código de otras personas.** Elige una biblioteca pequeña en GitHub y léela.
- **Ten un archivo de fragmentos.** Cada vez que resuelvas algo engorroso, guárdalo.
- **Atáscate de forma productiva.** Quince minutos por tu cuenta y luego pregunta. Las dos mitades
  de esa regla importan.
- **Vuelve a la documentación.** Ahora entenderás [el tutorial](https://docs.python.org/es/3/tutorial/)
  de una forma muy distinta a como lo habrías entendido en agosto.

---

## Gracias

Enseñar a programar es lo que más me gusta de este trabajo, sobre todo por
el momento en que todo encaja, y ese momento llega en una semana distinta para cada persona.

Gracias por las preguntas, por el código que escribiste a mano cuando copiarlo
habría sido más rápido, y por tener paciencia con un curso que te pide estar
confundido a propósito durante quince semanas.

Si construyes algo de lo que te sientas orgulloso después de que termine este curso, de verdad me gustaría
saberlo.

— **Dr. Timothy D. Bowman**

---

```{note}
**Una última cosa práctica.** Este libro sigue en línea después de que termine el semestre. Los
recorridos guiados, el glosario, la lista de referencias: todo sigue disponible, y
nada de ello requiere iniciar sesión en Canvas. Guárdalo en tus marcadores.
```

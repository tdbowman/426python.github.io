# Semana 14: Proyecto final de robótica

## Descripción general

¡Te damos la bienvenida a la semana 14, la culminación de tu recorrido con Python! Esta semana terminarás y presentarás el proyecto final del robot virtual, que demuestra todo lo que has aprendido.

## Mira: el proyecto final, juntarlo todo

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week14.html
:width: 100%
:label: week14-animation

**Animación de la semana 14 (0:55).** Un pequeño programa de robot que usa cada bloque del curso. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Bloque 3: objetos**

- Línea 1: un objeto Robot (semana 12) en el mundo de cuadrícula de la semana 13, con su propia fila, columna y orientación.

**Bloque 2: datos**

- Una lista (semana 6) registra por qué el robot hizo cada cosa. Cada entrada es una f-string (semana 3) con el número de paso.

**Bloques 1–2: lógica**

- Un bucle for (semana 5) con decisiones if/else (semana 2): el ciclo de percibir, decidir y actuar de la semana 13.

**Ejecútalo**

- Paso 0: despejado, así que avanza y anota el motivo.
- Paso 1: despejado otra vez.
- Paso 2: hay una estantería delante. Gira a la derecha y anota que estaba bloqueado.
- Paso 3: avanza.
- Paso 4: avanza hasta la meta. En el paso 5, `at_goal()` es True y el bucle se interrumpe.

**Bloque 3: archivos**

- Por último, guarda el registro en un archivo (semana 9). `"\n".join()` pone cada motivo en su propia línea. Ahora cualquiera puede ver qué hizo el robot, y por qué.

**Idea clave:** tu proyecto final es todas las semanas trabajando juntas. Los objetos guardan el estado del robot, los bucles y los if/else toman sus decisiones, las listas recuerdan el porqué y los archivos guardan un registro que puedes leer después. Un robot que se explica a sí mismo es más fácil de depurar y de confiar.
:::

## Objetivos de aprendizaje

- Completar un proyecto integral de simulación robótica
- Demostrar dominio de los conceptos del curso
- Presentar tu trabajo de forma profesional
- Reflexionar sobre tu recorrido de aprendizaje
- Planificar tus próximos pasos en la programación

## Lectura: ¿a quién sirve tu código?

Antes de terminar tu proyecto final, lee [¿A quién sirve tu código? Python, equidad y justicia](code-and-society.md). Usa el Python que ya conoces (cadenas, listas, diccionarios, sentencias `if` y archivos) para mostrar cómo los programas deciden quién encaja, esconden brechas detrás de los promedios y recuerdan más de lo que necesitan sobre las personas. Luego aplica su lista de comprobación a tu propio robot.

## Proyecto final: el reto del robot virtual

### Consigna del proyecto

> **Diseña e implementa un robot virtual controlado con Python que funcione en un entorno simulado y realice una tarea significativa usando principios de la programación, las estructuras de datos, la integración de sistemas y el comportamiento autónomo.**

---

## 🤖 Opciones de proyecto

Elige UNO de los siguientes tipos de proyecto:

### Opción 1: robot autónomo de biblioteca 📚 (¡ideal para estudiantes de LIS!)
**Tarea:** recorrer una biblioteca, localizar libros y esquivar obstáculos

**Funciones:**
- Recorrer la cuadrícula del piso de la biblioteca
- Encontrar libros en estanterías virtuales
- Esquivar obstáculos (mesas, usuarios, paredes)
- Responder a "consultas de búsqueda"
- Registrar todas las acciones en un archivo
- Volver a la base

**Requisitos técnicos:**
- Navegación en una cuadrícula
- Un algoritmo de planificación de rutas
- Detección de colisiones
- Lectura y escritura de archivos para el registro
- Función de búsqueda

---

### Opción 2: navegador de respuesta a emergencias 🚑
**Tarea:** encontrar las salidas en situaciones de emergencia

**Funciones:**
- Recorrer el plano de un edificio
- Encontrar el camino más corto a las salidas
- Dar prioridad a las rutas de evacuación
- Manejar caminos bloqueados
- Tomar decisiones con restricciones
- Informar continuamente de su estado

**Requisitos técnicos:**
- Un algoritmo de búsqueda de rutas
- Un sistema de prioridades
- Volver a planificar sobre la marcha
- Informes de estado

---

### Opción 3: robot de exploración guiado por IA 🧭
**Tarea:** explorar un territorio desconocido y hacer su mapa

**Funciones:**
- Exploración autónoma
- Hacer el mapa de un entorno desconocido
- Usar un algoritmo de decisión para elegir caminos
- Adaptar su comportamiento según lo que encuentra
- Aprender de la experiencia
- Generar una visualización del mapa

**Requisitos técnicos:**
- Una estrategia de exploración
- Una estructura de datos para el mapa
- Lógica de toma de decisiones
- Visualización de datos

---

### Opción 4: robot consciente de la ética 🧠
**Tarea:** tomar decisiones teniendo en cuenta la ética

**Funciones:**
- Enfrentarse a dilemas éticos
- Explicar el razonamiento de sus decisiones
- Mostrar consideraciones de equidad
- Registrar todas las decisiones y sus motivos
- Manejar prioridades en conflicto
- Informar sobre las compensaciones éticas

**Requisitos técnicos:**
- Un marco de decisión
- Registro con el razonamiento
- Un sistema de prioridades
- Generación de explicaciones

---

## 📋 Requisitos técnicos

### Pregrado (INF 426)

**Obligatorio:**
- ✅ Navegación del robot que funcione (avanzar, girar, percibir)
- ✅ Diseño con POO (la clase Robot y sus métodos)
- ✅ Un entorno de cuadrícula
- ✅ Detección y evasión de obstáculos
- ✅ Comportamiento de búsqueda de la meta
- ✅ Documentación del código (comentarios, docstrings)

**Opcional (para puntos extra):**
- Lectura y escritura de archivos para el registro
- Visualización de datos
- Un componente de IA o aprendizaje automático
- Búsqueda de rutas avanzada

### Posgrado (LIS 826)

**Obligatorio (todos los requisitos de pregrado, más):**
- ✅ Algoritmos avanzados (A*, Dijkstra o similares)
- ✅ Persistencia de datos (guardar y cargar el estado del robot)
- ✅ Manejo de errores completo
- ✅ Documentación profesional
- ✅ Análisis teórico en la reflexión

**Opcional (para un trabajo excepcional):**
- Integración de aprendizaje automático
- Coordinación de varios robots
- Visualización en tiempo real
- Interfaz web

---

## 📦 Entregables

### 1. Código en Python
**Archivo:** `robot_capstone.py` (u organizado como paquete)

**Debe incluir:**
- Código bien organizado y legible
- Diseño con POO (clases y métodos)
- Docstrings completos
- Comentarios en línea para la lógica compleja
- Una función de prueba o demostración
- Instrucciones de uso en el encabezado

**Lista de comprobación de la calidad del código:**
- [ ] Sigue la guía de estilo PEP 8
- [ ] Todas las funciones tienen docstrings
- [ ] Las variables tienen nombres descriptivos
- [ ] No hay números mágicos escritos a mano
- [ ] Incluye manejo de errores
- [ ] El código se ejecuta sin errores

---

### 2. Video de demostración (2-3 minutos)
**Archivo:** `demo_video.mp4` (o un enlace a YouTube/Vimeo)

**Debe mostrar:**
- El robot en acción
- Sus funciones principales
- La resolución de problemas en acción
- El proceso de toma de decisiones
- Un breve recorrido por el código

**Consejos:**
- Graba la pantalla mientras se ejecuta tu código
- Agrega una narración que explique lo que pasa
- Muestra 2-3 escenarios distintos
- Que sea conciso y centrado

---

### 3. Documentación en un README
**Archivo:** `README.md`

**Debe incluir:**
- El título y la descripción del proyecto
- ¿Qué problema resuelve el robot?
- Cómo ejecutar el programa
- Las dependencias necesarias
- Un ejemplo de uso
- Las funciones implementadas
- Las limitaciones conocidas
- Tu nombre y la fecha

**Hay una plantilla en el libro**

---

### 4. Ensayo de reflexión (2-3 páginas)
**Archivo:** `reflection.pdf` o `.docx`

**Debe tratar:**

**Para estudiantes de pregrado:**
- ¿Qué aprendiste con este proyecto?
- ¿Qué fue lo más difícil?
- ¿Cómo resolviste los problemas?
- ¿Cómo se relaciona con los conceptos del curso?
- ¿Qué mejorarías con más tiempo?

**Para estudiantes de posgrado (agrega):**
- ¿Cómo se relaciona esto con las ciencias de la información?
- ¿Cuáles son las implicaciones éticas?
- ¿Cómo se podría aplicar en bibliotecas u otros entornos de información?
- ¿Qué marcos teóricos se relacionan?

---

## 🎯 Rúbrica de calificación

| Categoría | Puntos pregrado | Puntos posgrado | Criterios |
|----------|-----------|-------------|----------|
| **Funcionalidad** | 30 | 25 | El robot funciona como se pretende |
| **Diseño con POO** | 20 | 20 | Uso adecuado de clases y métodos |
| **Conceptos de robótica** | 20 | 15 | Demuestra el ciclo de percibir, pensar y actuar |
| **Calidad del código** | 10 | 15 | Código limpio y documentado |
| **Documentación** | 10 | 10 | README y comentarios |
| **Presentación** | 10 | 10 | Calidad del video de demostración |
| **Reflexión** | - | 5 | Profundidad teórica (solo posgrado) |
| **Total** | **100** | **100** | |

**Puntos extra (+10 como máximo):**
- Funciones excepcionales
- Un enfoque creativo
- Algoritmos avanzados
- Una presentación sobresaliente
- Un trabajo digno de publicarse

---

## 📅 Calendario

### Las tareas de esta semana:

**Lunes y martes:**
- Termina el diseño del robot
- Completa la funcionalidad central
- Haz pruebas a fondo

**Miércoles y jueves:**
- Pule y agrega funciones
- Crea la documentación
- Graba el video de demostración

**Viernes:**
- Pruebas finales
- Termina la reflexión
- Entrega todos los archivos

**Día de las presentaciones:**
- Demostración en vivo de 5 minutos
- Preguntas y respuestas con la clase
- ¡A celebrar! 🎉

---

## 💡 Consejos para tener éxito

### Estrategia de desarrollo
1. **Empieza por lo básico**: primero haz que un robot sencillo se mueva
2. **Prueba poco a poco**: no lo escribas todo de una vez
3. **Haz commits a menudo**: usa Git para guardar versiones
4. **Documenta sobre la marcha**: no lo dejes para el final
5. **Pide ayuda**: usa las horas de consulta y los foros

### Errores frecuentes que debes evitar
❌ Intentar implementarlo todo de una vez  
❌ No probar los casos límite  
❌ Esperar hasta el último día  
❌ Olvidar la documentación  
❌ No manejar los errores  
❌ Hacer el código demasiado complejo  

### Patrones que funcionan
✅ Divide el proyecto en tareas pequeñas  
✅ Prueba cada componente por separado  
✅ Empieza sencillo y agrega funciones poco a poco  
✅ Pide comentarios pronto  
✅ Usa print para depurar  
✅ Mantén el código organizado y limpio  

---

## 🚀 Entrega

### Dónde entregar
- Sube todos los archivos a Canvas
- Fecha de entrega: CONSULTA CANVAS**

### Lista de archivos
- [ ] `robot_capstone.py` (tu código)
- [ ] `demo_video.mp4` (o un enlace)
- [ ] `README.md` (documentación)
- [ ] `reflection.pdf` (o .docx)
- [ ] Cualquier archivo adicional (mapas del mundo, datos, etc.)

### Cómo nombrar el archivo
`Apellido_Nombre_RobotCapstone.zip`

---

## 🎓 Solo para estudiantes de posgrado

### Entregable adicional: análisis teórico

**Un complemento de 1 página que trate:**
- La relación con la teoría de las ciencias de la información
- Bibliografía pertinente (3 citas o más)
- Consideraciones éticas propias del contexto de LIS
- Posibles aplicaciones reales en bibliotecas

---

## 🌟 Proyectos de ejemplo (para inspirarte)

### Sencillo pero completo
- Un robot de biblioteca que recorre los pasillos
- Usa la regla básica de la mano derecha
- Registra todos sus movimientos
- Encuentra libros por coordenadas

### Complejidad media
- Un navegador de emergencias con búsqueda de rutas
- Maneja obstáculos que cambian
- Visualiza las rutas
- Guarda las rutas en un archivo

### Avanzado
- Un robot con IA que aprende las rutas óptimas
- Coordinación de varios robots
- Visualización web en tiempo real
- Integración con una base de datos

---

## 📚 Recursos

### Del curso
- Semana 12: conceptos de POO
- Semana 13: fundamentos de la simulación robótica
- Los conceptos de todas las semanas anteriores

### Recursos externos
- La documentación de Python
- Stack Overflow
- Horas de consulta (martes de 2:30 a 3:30 p. m.)
- Foros de discusión

---

## 🎉 Después de este curso

### Ahora puedes:
✅ Escribir programas completos en Python desde cero  
✅ Usar todas las estructuras de datos principales  
✅ Conectarte a bases de datos y API  
✅ Aplicar los principios de la POO  
✅ Construir sistemas autónomos  
✅ Depurar código complejo  
✅ Pensar de forma computacional  

### Próximos pasos:
- **Python avanzado**: decoradores, generadores, async
- **Ciencia de datos**: Pandas, NumPy, scikit-learn
- **Desarrollo web**: Flask, Django
- **IA y aprendizaje automático**: TensorFlow, PyTorch
- **Contribuye al código abierto**

### Trayectorias profesionales:
- Analista de datos
- Desarrollador de software
- Diseñador de sistemas de información
- Bibliotecario digital
- Especialista en automatización
- Programador de investigación

---

## 🙏 ¡Gracias!

Gracias por tu esfuerzo y tu dedicación este semestre. Programar es un camino, no un destino. ¡Sigue programando, sigue aprendiendo y sigue construyendo!

**¡Ahora eres un programador de Python que puede construir robots!** 🤖

---

**¿Listo para construir?** ¡Repasa la [Semana 13: Fundamentos de la robótica](../week13/overview.md) si necesitas ayuda!

**¿Preguntas?** ¡Ven a las horas de consulta o escribe en el foro de discusión!

**¡Mucha suerte!** 🚀

---

## 🤖 Primero los fundamentos: la IA y esta semana

A estas alturas puedes leer, probar y cuestionar el código, lo haya escrito quien lo haya escrito. Esa es la habilidad que hace que las herramientas de IA para programar sean útiles en lugar de riesgosas.

## Lista de comprobación de la entrega final

Antes de entregar, comprueba que:
- [ ] El código se ejecuta sin errores
- [ ] Todas las funciones trabajan como se describe
- [ ] La documentación está completa
- [ ] El video de demostración es claro y conciso
- [ ] La reflexión responde a todas las preguntas
- [ ] Los archivos tienen el nombre correcto
- [ ] Todo está en UN solo archivo zip
- [ ] Lo entregaste en Canvas antes de la fecha límite

**¡Ahora ve a construir un robot increíble!** 🎉

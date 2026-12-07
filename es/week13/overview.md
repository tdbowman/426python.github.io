# Semana 13: Simulación robótica

## Descripción general

¡Te damos la bienvenida a la semana 13! Aquí es donde todo se junta. Vas a aplicar todas tus habilidades de Python para construir y controlar un robot virtual, ¡sin necesidad de hardware!

## Mira: robótica, percibir, decidir, actuar

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week13.html
:width: 100%
:label: week13-animation

**Animación de la semana 13 (0:58).** Un robot virtual que lee sus sensores y elige qué hacer. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Prepara la escena**

- GridWorld, Robot y GRID vienen del código del libro de esta semana. Nuestro robot empieza en la fila 0, columna 0, mirando al este, entre estanterías (▥), con una meta (★).

**El bucle**

- En cada paso: percibe el mundo, decide con if/else y luego actúa. Los comentarios # nombran cada parte.

**Ejecútalo**

- Paso 0: no está en la meta ni hay un obstáculo delante, así que se ejecuta la rama else: avanzar.
- Paso 1: sigue despejado. Avanza otra vez.
- Paso 2: `obstacle_ahead()` detecta una estantería. El robot decide girar a la derecha y ahora va hacia el sur.
- Paso 3: el camino hacia el sur está despejado. Avanza.
- Paso 4: avanza hasta la casilla de la meta.
- Paso 5: `at_goal()` es True, así que break termina el bucle antes de tiempo. `range(12)` era solo un límite de seguridad.
- Cinco acciones para llegar a la meta, todas elegidas por el propio robot.

**Idea clave:** los robots perciben, deciden y actúan, una y otra vez. Cada vuelta del bucle lee los sensores, elige una acción con if/else y cambia el estado del robot. Un límite como `range(12)` evita que un robot confundido se quede dando vueltas para siempre.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Diseñar e implementar un robot virtual con POO
- Crear un entorno de simulación en forma de cuadrícula
- Implementar sensores para el robot (distancia, detección de obstáculos)
- Programar algoritmos de toma de decisiones
- Usar el bucle de control de percibir, pensar y actuar
- Llevar un robot del inicio a la meta
- Registrar y analizar el comportamiento del robot
- Depurar sistemas autónomos

## Temas

1. **Fundamentos de la robótica**
   - ¿Qué es la robótica? (percibir + decidir + actuar)
   - Por qué importa la simulación
   - Aplicaciones en el mundo real

2. **El entorno virtual**
   - Mundos de cuadrícula
   - Coordenadas y posiciones
   - Obstáculos y metas
   - Visualización

3. **Diseño del robot (POO)**
   - La estructura de la clase Robot
   - El estado (posición, dirección, situación)
   - Los métodos (avanzar, girar, percibir)
   - Herencia para distintos tipos de robot

4. **Sensores**
   - Sensores virtuales de distancia
   - Detección de obstáculos
   - Detección de la meta
   - Procesamiento de los datos de los sensores

5. **Toma de decisiones**
   - El bucle de percibir, pensar y actuar
   - Lógica condicional para navegar
   - Fundamentos de la planificación de rutas
   - Qué hacer cuando el robot se atasca

6. **Sistemas de control**
   - Comportamiento autónomo
   - Control manual frente a automático
   - Programación orientada a eventos
   - Manejo de errores

## Tareas de esta semana

```{note}
Esta semana se centra en construir las bases de tu proyecto final
```

- **Proyecto final de robótica**: se asigna esta semana; define qué proyecto harás y tu plan de diseño (se entrega el viernes de la semana 15)
- **Tarea 3** *(opcional, con puntos extra)*: se entrega esta semana (de la semana 12)
- **Experimenta**: prueba distintos comportamientos del robot
- **Discusión semanal**: comparte ideas para tu robot

## Conceptos clave

```{important}
**Robótica = percibir + decidir + actuar**

Este es el bucle central:
1. **Percibir**: obtener información sobre el entorno
2. **Decidir**: procesar los datos y elegir una acción
3. **Actuar**: ejecutar la acción
4. **Repetir**: dar vueltas continuamente
```


## Lecturas

**Obligatorias:**
- Por definir

**Recomendadas**
- [Documentación de RobotPy](https://robotpy.readthedocs.io/en/stable/) (en inglés)
- [Webots: servicios de simulación robótica](https://cyberbotics.com/) (en inglés)
- [Robot Framework](https://robotframework.org/) (en inglés)
   - [A New Python API for Webots Robotics Simulations. 22 de julio de 2022.](https://proceedings.scipy.org/articles/majora-212e5952-016) (en inglés)


---

¡Empecemos con los [Fundamentos de la robótica](robotics-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

La IA escribe bucles de control para robots. Detenerse de forma segura y manejar los datos de sensores que faltan es como revisas el código que mueve cosas en el mundo real. Los capítulos de esta semana terminan con una **comprobación de IA**.


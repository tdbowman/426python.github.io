# Bloque 4: Python + robótica (proyecto final sin hardware)

**Duración:** semanas 13-15
**Pregunta central:** *¿Cómo perciben, deciden y actúan los sistemas de software?*

---

## 🤖 Temas del bloque

Este bloque lo reúne todo en un proyecto final emocionante: **construir un robot virtual que piensa y actúa con Python.**

Aplicarás la POO, los bucles, las condicionales, las estructuras de datos y los algoritmos para crear un agente autónomo que recorre un entorno simulado, toma decisiones y cumple tareas, ¡todo sin ningún hardware físico!

### ¿Qué es la "robótica sin hardware"?

**Robótica** = percepción + toma de decisiones + acción

No necesitas motores ni circuitos para aprender los conceptos de la robótica. Los profesionales de la robótica usan la simulación para:
- **Crear prototipos**: probar ideas antes de construir el hardware
- **Seguridad**: simular escenarios peligrosos
- **Escala**: ejecutar miles de robots en paralelo
- **Accesibilidad**: sin costos de equipo

**Tu robot virtual va a:**
- Recorrer un mundo en forma de cuadrícula
- Detectar obstáculos y metas
- Tomar decisiones a partir de datos
- Ejecutar acciones y registrar su comportamiento
- Demostrar conceptos reales de robótica

---

## 📚 Lo que vas a aprender

### Competencias centrales
- **Sistemas de control**: programar un comportamiento autónomo
- **Máquinas de estados**: diseñar la lógica de decisión
- **Abstracción de sensores**: trabajar con entradas simuladas
- **Planificación de rutas**: ir del inicio a la meta
- **Integración de sistemas**: combinar todos los conceptos del curso

### Conceptos de robótica (¡sin hardware!)
✅ **Percepción**: sensores virtuales (distancia, obstáculos)  
✅ **Toma de decisiones**: lógica condicional y algoritmos  
✅ **Acción**: comandos de movimiento (avanzar, girar, detenerse)  
✅ **Estado**: llevar la cuenta de la posición y el estado del robot  
✅ **Bucles de control**: ciclo continuo de percibir, pensar y actuar  
✅ **Registro**: guardar el comportamiento del robot para analizarlo  

### Habilidades técnicas
✅ Programación orientada a objetos (POO)  
✅ Diseño de clases para robots  
✅ Navegación en una cuadrícula  
✅ Algoritmos de búsqueda de rutas  
✅ Programación orientada a eventos  
✅ Marcos de simulación  

---

## 📅 Temas por semana

### [Semana 13: Simulación robótica](../week13/overview.md) **← ¡NUEVO!**
- Entornos de robots virtuales
- Navegación en un mundo de cuadrícula
- Simulación de sensores (distancia, obstáculos)
- Algoritmos de toma de decisiones
- Fundamentos de la búsqueda de rutas
- Bucles de control (percibir, pensar, actuar)

**Concepto clave:** la simulación enseña principios reales de la robótica

**Lo que vas a construir:**
- Un mundo de cuadrícula (un entorno 2D)
- Un robot virtual que se mueve por él
- Sensores que detectan obstáculos
- Lógica para navegar y tomar decisiones

### [Semana 14: proyecto final](../week14/overview.md)
- Construye un sistema completo de robot virtual
- Elige entre estas opciones de proyecto:
  - Robot autónomo para la biblioteca
  - Navegador de respuesta a emergencias
  - Robot explorador guiado por IA
  - Robot que toma decisiones con criterios éticos
- Planifica rutas con búsqueda en anchura y A* ([Planificación de rutas](../week14/path-planning.ipynb))
- Haz la demostración de tu robot en clase (5 minutos, en la última sesión)

**Concepto clave:** sintetiza todo lo que has aprendido

### Semana 15: semana de trabajo del proyecto final
- No hay material nuevo: es tu semana para construir y entregar
- Pruebas finales y depuración
- README, docstrings y el video de demostración opcional (puntos extra)
- Reflexión
- Entrega tu notebook y tu reflexión en Canvas a más tardar el viernes

**Concepto clave:** entregar es parte del trabajo

---

## 🎯 Proyecto final: el reto del robot virtual

### Consigna del proyecto

> **Diseña e implementa un robot virtual controlado con Python que funcione en un entorno simulado y realice una tarea significativa usando principios de la programación, los datos y la IA.**

### Opciones de proyecto

**🧭 Opción 1: robot autónomo de biblioteca** (¡ideal para estudiantes de LIS!)
- Recorre una cuadrícula que representa el piso de una biblioteca
- Localiza libros en estanterías virtuales
- Esquiva obstáculos (mesas, usuarios)
- Responde a "consultas de búsqueda"
- Registra todas sus acciones en un archivo

**🚑 Opción 2: navegador de respuesta a emergencias**
- Encuentra las salidas de un edificio
- Da prioridad a las rutas de evacuación
- Maneja caminos bloqueados
- Toma decisiones con restricciones

**🤖 Opción 3: robot de exploración guiado por IA**
- Explora un territorio desconocido
- Usa un modelo sencillo de aprendizaje automático para decidir
- Adapta su comportamiento según los datos
- Hace un mapa del entorno

**🧠 Opción 4: robot consciente de la ética**
- Se enfrenta a dilemas éticos
- Debe explicar sus decisiones
- Muestra problemas de equidad y sesgo
- Registra su proceso de razonamiento

### Requisitos técnicos

| Requisito | Pregrado (INF 426) | Posgrado (LIS 826) |
|-------------|------------------------|-------------------|
| Lógica de movimiento | ✔️ Obligatorio | ✔️ Obligatorio |
| Diseño con POO | ✔️ Obligatorio | ✔️ Obligatorio (avanzado) |
| Almacenamiento de datos | Opcional | ✔️ Obligatorio |
| Algoritmo de planificación de rutas (A*, Dijkstra) | Opcional | ✔️ Obligatorio |
| Componente de IA o aprendizaje automático | Opcional | Opcional |
| Documentación | Moderada | Extensa |
| Reflexión | ✔️ Obligatoria | ✔️ Obligatoria (teórica) |

### Entregables

Puedes trabajar sin compañero o con un compañero.

1. **Jupyter Notebook** (`LastName_FirstName_RoboticsCapstone.ipynb`)
   - Bien organizado y comentado
   - Usa los principios de la POO
   - Demuestra conceptos de robótica

2. **Video de demostración** (2-3 minutos, opcional, con puntos extra)
   - Muestra el robot en acción
   - Explica las características clave
   - Demuestra la toma de decisiones

3. **Documentación en un README**
   - Una explicación en lenguaje sencillo
   - Cómo ejecutar el programa
   - Qué hace el robot y por qué

4. **Ensayo de reflexión**
   - Relaciona los conceptos del curso con el comportamiento del robot
   - Comenta los retos y las soluciones
   - Relaciónalo con las ciencias de la información (estudiantes de LIS)

---

## 🎯 Habilidades que vas a consolidar

Al terminar el Bloque 4, podrás:

### Diseño de sistemas
- Diseñar sistemas autónomos completos
- Integrar varios componentes
- Pensar en el estado y el comportamiento
- Planificar antes de programar

### Pensamiento robótico
- Comprender los bucles de percibir, pensar y actuar
- Diseñar algoritmos de decisión
- Manejar la incertidumbre y los errores
- Registrar y analizar el comportamiento

### Terminar un proyecto
- Construir algo sustancial desde cero
- Documentar y presentar tu trabajo
- Depurar sistemas complejos
- Demostrar dominio

---

## 🌟 Por qué importa este bloque

### La robótica es ciencia de la información

Para los estudiantes de LIS, la robótica se relaciona directamente con:

**Automatización y bibliotecas:**
- Sistemas de recuperación automatizada
- Robots que revisan el orden de las estanterías
- Gestión de inventario

**Arquitectura de la información:**
- Sistemas de navegación (físicos y digitales)
- Orientación y búsqueda
- Sistemas de apoyo a la decisión

**IA y ética:**
- Toma de decisiones algorítmica
- Sesgo en los sistemas automatizados
- Diseño con una persona en el circuito

**Diseño de sistemas:**
- Los sistemas de información como actores
- Flujo de datos y control
- Registro y rendición de cuentas

### Aplicaciones en el mundo real

Tus habilidades con el robot virtual sirven para:
- **Bots web**: tareas web automatizadas
- **Flujos de datos**: procesamiento automatizado
- **Chatbots**: IA conversacional
- **IA de videojuegos**: el comportamiento de los personajes no jugadores
- **Simulación**: modelar sistemas complejos

---

## 💡 Lo que has aprendido (en todo el curso)

### Bloque 1 → Fundamentos
- Variables, funciones, flujo de control
- **En los robots:** la lógica básica y el movimiento

### Bloque 2 → Estructuras de datos
- Listas, diccionarios, bucles
- **En los robots:** registrar obstáculos, rutas y estado

### Bloque 3 → Sistemas
- Archivos, API, bases de datos, POO
- **En los robots:** registrar el comportamiento, diseñar clases

### Bloque 4 → Robótica
- **Síntesis:** ¡todo se junta!

---

## 🚀 Herramientas y tecnologías

### Bibliotecas de Python para la simulación robótica

**Para principiantes:**
- `pygame`: muestra visual del mundo de cuadrícula
- `turtle`: gráficos sencillos de movimiento
- La biblioteca estándar: no hay que instalar nada

**Avanzadas (opcionales):**
- `pybullet`: simulación basada en la física
- `mesa`: modelado basado en agentes
- `matplotlib`: visualización

**No necesitas hardware especial:**
- Todo se ejecuta en Python
- Un entorno simulado
- Sensores y actuadores virtuales

---

## 📝 Rúbrica de calificación (proyecto final)

| Categoría | Puntos | Criterios |
|----------|--------|----------|
| **Funcionalidad** | 30 | El robot funciona como se pretende |
| **Diseño con POO** | 20 | Uso adecuado de las clases |
| **Conceptos de robótica** | 20 | Demuestra el ciclo de percibir, pensar y actuar |
| **Calidad del código** | 10 | Código limpio y documentado |
| **Documentación** | 10 | README y comentarios |
| **Presentación** | 10 | Video de demostración y reflexión |
| **Total** | **100** | |

**Extra (+10):** funciones excepcionales, integración de IA, un enfoque creativo

---

## 🎓 Estudiantes de posgrado (LIS 826)

Expectativas adicionales:

**Técnicas:**
- Algoritmos más sofisticados
- Integración obligatoria de IA o aprendizaje automático
- Manejo de errores completo
- Documentación profesional

**Teóricas:**
- Relacionarlo con la teoría de las ciencias de la información
- Analizar las implicaciones éticas
- Hacer una crítica de la automatización y el sesgo
- Proponer aplicaciones en el mundo real

**Reflexión:**
- ¿Cómo se relaciona esto con la automatización de bibliotecas?
- ¿Qué consideraciones éticas hay?
- ¿Cómo podría afectar al trabajo con la información?

---

## 🚀 Para empezar

**Construye tus bases:** [Semana 12: Programación orientada a objetos](../week12/overview.md) (ahora la última semana del Bloque 3)

**Luego crea tu robot:** [Semana 13: Simulación robótica](../week13/overview.md)

**O repasa:** [Bloque 3: Sistemas e integración](../block03/overview.md)

---

## 📊 Estructura del bloque

```
Bloque 4: Python + robótica
├── Semana 13: Simulación robótica ← ¡NUEVO!
├── Semana 14: Proyecto final
└── Semana 15: semana de trabajo del proyecto final (entrega)

Anterior: Bloque 3 ← Sistemas e integración
Completo: el recorrido de todo el curso 🎉
```

---

## 🎉 Reflexiones finales

**No solo estás aprendiendo Python: te estás convirtiendo en alguien que construye.**

Al terminar el Bloque 4, habrás:
- ✅ Construido un sistema autónomo completo
- ✅ Aplicado cada concepto del curso
- ✅ Creado algo que puedes demostrar y compartir
- ✅ Demostrado que puedes diseñar y construir software

**Y podrás decir:** *"¡Construí un robot en Python!"* (y decirlo en serio) 🤖

---

**¿Listo para construir tu robot?** ¡Vamos! 🚀

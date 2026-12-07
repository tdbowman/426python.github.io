# Bloque 3: Sistemas, API, IA y pensamiento en objetos

**Duración:** semanas 8-12
**Pregunta central:** *¿Cómo interactúan los programas con otros sistemas y cómo toman decisiones?*

---

## 🎯 Temas del bloque

Este bloque te lleva más allá de los programas aislados. Aprenderás a integrarte con sistemas externos, trabajar con API web, manejar bases de datos y comprender la programación orientada a objetos.

El software moderno no existe aislado: se conecta a bases de datos, API, servicios en la nube y modelos de IA. El Bloque 3 te enseña a construir programas que interactúan con el amplio mundo de los sistemas de software.

---

## 📚 Lo que vas a aprender

### Competencias centrales
- **Pensamiento modular**: diseñar sistemas como componentes conectados
- **Integración de sistemas**: conectarte a bases de datos, API y servicios
- **Alfabetización de "caja negra"**: usar la IA y los sistemas externos sin conocer su funcionamiento interno
- **Persistencia de datos**: guardar y recuperar información
- **Comunicación por red**: obtener y enviar datos por internet

### Habilidades técnicas
✅ Módulos y organización del código  
✅ Lectura y escritura de archivos  
✅ Procesamiento de archivos CSV  
✅ Peticiones HTTP y API web  
✅ Análisis y generación de JSON  
✅ SQL y bases de datos PostgreSQL  
✅ Programación orientada a objetos (POO)  
✅ Clases y herencia  

---

## 📅 Temas por semana

### [Semana 8: Módulos](../week08/overview.md)
- ¿Qué son los módulos y por qué usarlos?
- Importar desde la biblioteca estándar de Python
- Crear tus propios módulos
- Organizar el código en varios archivos
- Estructura de los paquetes

**Concepto clave:** los módulos organizan el código y permiten reutilizarlo

### [Semana 9: archivos y análisis de datos](../week09/overview.md)
- Abrir, leer y escribir archivos
- Modos de archivo (`r`, `w`, `a`)
- La sentencia `with`
- Procesamiento de archivos CSV
- Manejo de errores en las operaciones con archivos
- Análisis de datos con pandas y NumPy (para la tarea 2)

**Concepto clave:** los archivos conservan los datos después de que el programa termina

### [Semana 10: Datos de internet y API](../week10/overview.md)
- ¿Qué son las API?
- Hacer peticiones HTTP con la biblioteca `requests`
- Analizar respuestas JSON
- Trabajar con API web reales
- Manejo de errores y límites de uso

**Concepto clave:** las API permiten que los programas hablen con otros programas

### [Semana 11: JSON, SQL y PostgreSQL](../week11/overview.md)
- Trabajar con JSON en Python
- Conectarte a bases de datos PostgreSQL
- Ejecutar consultas SQL desde Python
- Consultas parametrizadas seguras
- Guardar y recuperar datos estructurados

**Concepto clave:** las bases de datos manejan datos a gran escala

### [Semana 12: Programación orientada a objetos](../week12/overview.md)
- Repaso de clases y objetos
- Diseñar clases de robots
- Métodos para el comportamiento del robot
- Herencia (distintos tipos de robots)
- Encapsulamiento y manejo del estado

**Concepto clave:** los robots son objetos con estado y comportamiento

**Conexión con la robótica:**
```python
class Robot:
    def __init__(self, x, y):
        self.x = x  # Posición
        self.y = y
        self.direction = "north"
    
    def move_forward(self):
        # Lógica de movimiento
        pass
    
    def sense_obstacle(self):
        # Busca obstáculos
        pass
```

---

## 📝 Tareas de este bloque

### Tareas de programación
- **Tarea 2: análisis de datos con Pandas y NumPy** (se asigna en la semana 8 y se entrega en la semana 11)
  - Carga un conjunto de datos de al menos 100 filas, límpialo, analízalo y redacta lo que encontraste
  - Se enseña en [Análisis de datos con Pandas y NumPy](../week09/pandas-numpy.ipynb) (semana 9)

- **Tarea 3: construir un modelo de IA sencillo** *(opcional, con puntos extra; se asigna en la semana 12 y se entrega en la semana 13)*
  - Construye un pequeño sistema de generación aumentada por recuperación (RAG) con al menos diez documentos tuyos
  - Evalúalo con honestidad e informa de tu metodología
  - Se explica paso a paso en el capítulo opcional [Generación aumentada por recuperación, paso a paso](../week12/rag-step-by-step.ipynb)

### Reflexiones personales
- **Reflexión n.º 2**: IA y automatización
- **Reflexión n.º 3**: ética de los datos y privacidad
- **Reflexión n.º 4**: los retos de integrar sistemas

---

## 🎯 Habilidades que vas a consolidar

Al terminar el Bloque 3, podrás:

### Pensamiento modular
- Dividir los programas en componentes lógicos
- Diseñar módulos reutilizables
- Organizar el código en varios archivos
- Importar y usar bibliotecas externas

### Integración de sistemas
- Conectarte a API web
- Consultar bases de datos
- Leer y escribir archivos
- Manejar con elegancia los errores de red

### Soltura con los datos
- Analizar el JSON de las API
- Ejecutar consultas SQL
- Transformar datos de un formato a otro
- Validar y limpiar datos externos

### Diseño orientado a objetos
- Crear clases y objetos
- Usar la herencia para reutilizar código
- Diseñar sistemas con los principios de la POO
- Entender cuándo conviene la POO

---

## 🌟 Por qué importa este bloque

**El Bloque 3 te convierte en alguien que piensa en sistemas.** Las aplicaciones modernas son sistemas de sistemas:

### Contexto del mundo real

**Aplicaciones web:**
- Interfaz ↔ API ↔ base de datos
- La interfaz de usuario habla con el servidor mediante una API
- El servidor consulta los datos en la base de datos

**Flujos de datos:**
- API → JSON → procesamiento → base de datos → informes
- Obtener datos, transformarlos, guardarlos y analizarlos

**Aplicaciones de IA:**
- Datos → modelo → predicciones → acción
- Darles datos a los modelos y recibir predicciones

### Sobre la base de los bloques 1-2
- **Bloque 1:** aprendiste a escribir código
- **Bloque 2:** aprendiste a trabajar con datos
- **Bloque 3:** aprendes a conectar sistemas

### Preparación para el Bloque 4
El Bloque 4 aplica todo a la simulación robótica:
- La POO para diseñar las clases del robot
- La lectura y escritura de archivos para registrar las acciones del robot
- El pensamiento en sistemas para controlar robots virtuales

---

## 💡 Consejos para tener éxito

### Estrategia semana a semana

**Semana 8:** organiza tu código desde el principio; los buenos hábitos importan  
**Semana 9:** usa siempre `with` con los archivos; es más seguro y limpio  
**Semana 10:** prueba primero con peticiones pequeñas a la API; entiende antes de escalar  
**Semana 11:** practica SQL por separado; es otro lenguaje  
**Semana 12:** dibuja tus clases en papel antes de programarlas  

### Hábitos de estudio
1. **Construye proyectos pequeños**: app del clima, agregador de noticias, registrador de datos
2. **Lee la documentación**: las API y las bibliotecas tienen documentación excelente
3. **Maneja los errores**: usa siempre try/except con los sistemas externos
4. **Prueba poco a poco**: no escribas 100 líneas antes de probar
5. **Aprende los patrones**: casi todo el código de API y bases de datos sigue plantillas

### Patrones comunes que debes dominar

**Patrón de petición a una API:**
```python
import requests

response = requests.get(url, params=params)
if response.ok:
    data = response.json()
    # Procesa los datos
else:
    print(f"Error: {response.status_code}")
```

**Patrón de consulta a una base de datos:**
```python
with psycopg.connect(**conn_params) as conn:   # cierra la conexión al terminar
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM table WHERE condition")
        results = cursor.fetchall()
        # Procesa los resultados
```

**Patrón de lectura y escritura de archivos:**
```python
with open("file.txt", "r") as f:
    data = f.read()
    # Procesa los datos
```

**Patrón de POO:**
```python
class Robot:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        # Lógica de movimiento
        pass
```

---

## 🔒 Conceptos importantes

### Buenas prácticas con las API
- **Límites de uso**: no hagas demasiadas peticiones
- **Claves de API**: mantenlas en secreto y nunca las subas a Git
- **Manejo de errores**: las redes fallan; manéjalo con elegancia
- **Caché**: no vuelvas a pedir los mismos datos

### Buenas prácticas con las bases de datos
- **Consultas parametrizadas**: evitan la inyección de SQL
- **Manejo de conexiones**: cierra siempre las conexiones
- **Transacciones**: agrupa las operaciones relacionadas
- **Copias de seguridad**: la pérdida de datos es permanente

### Conciencia de seguridad
- Nunca escribas contraseñas dentro del código
- Usa variables de entorno para los secretos
- Valida toda entrada externa
- Maneja los errores sin exponer información confidencial

---

## 🚀 Para empezar

**Continúa desde el Bloque 2:** [Semana 8: Módulos](../week08/overview.md)

**O repasa:** [Bloque 2: Estructuras de datos](../block02/overview.md)

---

## 📊 Estructura del bloque

```
Block 3: Systems, APIs, AI & Object Thinking
├── Week 8: Modules
├── Week 9: Files & Data Analysis
├── Week 10: Internet Data & APIs
├── Week 11: JSON, SQL & PostgreSQL
└── Week 12: Object-Oriented Programming

Previous: Block 2 ← Data Structures
Next: Block 4 → Python + Robotics
```

---

## 🎓 Estudiantes de posgrado (LIS 826)

En el Bloque 3 es donde el trabajo de posgrado se diferencia:

**Requisitos adicionales:**
- Una comprensión teórica más profunda de la arquitectura de sistemas
- Integraciones más complejas (varias API y bases de datos)
- Análisis crítico de los sistemas de IA y sus sesgos
- Manejo avanzado de errores y casos límite
- Estándares de documentación y pruebas

**Reflexiones:**
- Analiza los sistemas de IA que usas a diario
- Evalúa las implicaciones para la privacidad de los datos
- Critica la automatización y sus efectos
- Conéctalo con la teoría de las ciencias de la información

---

**Recuerda:** no solo estás aprendiendo API y bases de datos; estás aprendiendo a pensar en los programas como parte de ecosistemas más amplios.

**¿Lista o listo para integrar sistemas?** ¡Conectémonos! 🌐

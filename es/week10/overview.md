# Semana 10: Datos de internet y API

## Descripción general

¡Te damos la bienvenida a la semana 10! Aprende a obtener datos de internet y a trabajar con API web para acceder a fuentes de datos del mundo real.

## Mira: datos de internet y API

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week10.html
:width: 100%
:label: week10-animation

**Animación de la semana 10 (0:53).** Pedirle datos a otro programa y leer su respuesta. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Pregunta**

- Una API es una dirección web hecha para programas en lugar de para personas. Le preguntaremos a la API de búsqueda de Open Library por Dune.
- params= construye por nosotros la parte ?q=dune&limit=1 de la dirección. timeout=10 se detiene con un error si el servidor se queda callado 10 segundos, en lugar de esperar para siempre.
- El servidor responde. El código de estado 200 significa OK.

**Lee la respuesta**

- Revisa primero: r.ok es True si la respuesta es buena. Si el servidor responde con un código de error, lo imprimimos en lugar de intentar leer datos malos.
- La respuesta es texto JSON. `r.json()` lo convierte en un diccionario de Python. (Aquí está recortado: el real es mucho más grande.)
- `data["docs"]` es una lista de resultados, y [0] toma el primero, que a su vez es un diccionario.
- Saca los campos que necesitamos: Dune, publicado por primera vez en 1965.

**Idea clave:** una API permite que tu programa le pida datos a otro programa. Envía una petición con params= y un timeout=, revisa el estado antes de confiar en la respuesta y luego usa `.json()` para convertirla en diccionarios y listas.
:::

## Objetivos de aprendizaje

- Comprender qué son las API y cómo funcionan
- Hacer peticiones HTTP con la biblioteca `requests`
- Analizar los datos JSON de las API
- Manejar las respuestas y los errores de las API
- Trabajar con API reales (clima, noticias, etc.)
- Construir programas que obtienen datos en vivo

## Temas

1. **Lo básico de las API**
   - ¿Qué es una API?
   - Las API REST
   - Métodos HTTP (GET, POST)
   - Claves de API y autenticación

2. **La biblioteca requests**
   - Instalar requests
   - Hacer peticiones GET
   - Manejar las respuestas
   - Códigos de estado

3. **Trabajar con JSON**
   - Analizar respuestas JSON
   - Extraer datos
   - Estructuras JSON anidadas

4. **API prácticas**
   - API del clima
   - API de noticias
   - Fuentes de datos públicas
   - Límites de uso y buenas prácticas

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Tarea 2**: sigue trabajando (se entrega en la semana 11)
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Mastrodomenico: capítulo 18
   - Repasa los materiales del curso sobre módulos

**Recomendadas (en inglés):**
- [Real Python - API Integration](https://realpython.com/api-integration-in-python/)
- [Moesif - API Tutorial](https://www.moesif.com/blog/technical/api-development/Python-API-Tutorial/)


---

## Datos de internet y API: guía rápida

### Instalar requests

```bash
pip install requests --break-system-packages
```

### Petición básica a una API

```python
import requests

# Haz una petición GET (JSONPlaceholder es una API gratuita para practicar)
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# Comprueba si salió bien
if response.status_code == 200:
    data = response.json()  # Analiza el JSON
    print(data)
else:
    print(f"Error: {response.status_code}")
```

### Trabajar con datos JSON

```python
import requests

# Obtén el clima actual de River Forest, IL, desde Open-Meteo (gratis, sin clave de API)
url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 41.89, "longitude": -87.81,
          "current": "temperature_2m,wind_speed_10m", "temperature_unit": "fahrenheit"}
response = requests.get(url, params=params)
data = response.json()

# Accede a los datos: el JSON se convierte en diccionarios anidados
temperature = data["current"]["temperature_2m"]
wind = data["current"]["wind_speed_10m"]

print(f"Temperature: {temperature}°F")
print(f"Wind speed: {wind} km/h")
```

### Usar claves de API

```python
import requests

# Solo es un patrón: para ejecutarlo necesitas un servicio real y tu propia clave.
# Mantén las claves reales fuera de tu código (el capítulo de API de esta semana muestra cómo).
API_KEY = "your-api-key-here"
url = "https://api.example.com/data"

# Pasa la clave de API como parámetro
params = {"apikey": API_KEY}
response = requests.get(url, params=params)

if response.ok:
    data = response.json()
    print(data)
```

### Manejo de errores

```python
import requests

try:
    response = requests.get("https://api.example.com/data", timeout=5)
    response.raise_for_status()  # Lanza un error si el estado es malo
    data = response.json()
    print(data)
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
```

### Ejemplo práctico: app del clima

```python
import requests

def get_weather(city, api_key):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "imperial"
    }
    
    response = requests.get(url, params=params)
    
    if response.ok:
        data = response.json()
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return f"{city}: {temp}°F, {desc}"
    else:
        return f"Error getting weather for {city}"

# Úsalo
weather = get_weather("Chicago", "your-api-key")
print(weather)
```

## API gratuitas populares

- **OpenWeatherMap**: datos del clima
- **NewsAPI**: titulares de noticias
- **JSONPlaceholder**: datos falsos para hacer pruebas
- **REST Countries**: información de países
- **CoinGecko**: datos de criptomonedas

## 🤖 Primero los fundamentos: la IA y esta semana

La IA inventa direcciones de API y escribe las claves dentro del código. Leer la documentación y examinar el JSON real es la forma de revisar su trabajo. Los capítulos de esta semana terminan con una **comprobación de IA**.

## Resumen

✅ **API**: acceden a datos de servicios web  
✅ **requests**: la biblioteca de Python para HTTP  
✅ **JSON**: el formato de datos común en las API  
✅ **Peticiones GET**: obtienen datos  
✅ **Manejo de errores**: para los problemas de red  
✅ **Datos reales**: construye apps con información en vivo  

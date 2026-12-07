# Trabajar con API web en Python

## ¿Qué es una API?

Una **API** (interfaz de programación de aplicaciones) es una puerta que un programa abre para que otros programas le pidan cosas. Cuando consultas el clima en tu teléfono, la app no es dueña de los datos del clima: se los pide a la API de un servicio meteorológico y muestra la respuesta.

Ya has usado API sin saber que se llamaban así. `len()` forma parte de la API de Python. Lo nuevo de esta semana es que el programa al que le preguntas vive en **la computadora de otra persona**, y llegas a él por internet.

```python
# Hasta ahora: datos que escribiste o leíste de un archivo
temperatures = [72, 68, 75, 80]

# Esta semana: datos en vivo, que no creaste tú
# (obtenido de un servicio meteorológico por internet)
```

```{note}
Una **API web** es simplemente una URL que devuelve datos en lugar de una página web. Ábrela en tu navegador y verás texto en bruto, normalmente JSON.
```

## Cómo funciona una petición

Toda llamada a una API son los mismos cuatro pasos:

1. Tu programa **envía una petición** a una URL
2. El servidor **hace algo** (busca datos, ejecuta una búsqueda)
3. El servidor **devuelve una respuesta**: un código de estado y un cuerpo
4. Tu programa **lee la respuesta** y usa los datos

### Métodos HTTP

| Método | Significa | Lo usarás para |
|--------|-------|------------------|
| `GET` | "Dame esto" | Obtener datos: el 95 % de lo que harás esta semana |
| `POST` | "Aquí va algo nuevo" | Crear un registro, enviar un formulario |
| `PUT` | "Reemplaza esto" | Actualizar un registro existente |
| `DELETE` | "Quita esto" | Eliminar un registro |

### Códigos de estado

El servidor siempre te dice cómo le fue. Aprende estos cinco:

| Código | Significado | Qué hacer |
|------|---------|------------|
| `200` | OK: funcionó | Lee los datos |
| `400` | Petición incorrecta | Enviaste algo mal formado. Revisa tus parámetros |
| `401` / `403` | No autorizado / Prohibido | Falta la clave de API o es incorrecta |
| `404` | No encontrado | Revisa la URL y el ID que pediste |
| `429` | Demasiadas peticiones | Llegaste a un límite de uso. Ve más despacio |
| `500` | Error del servidor | Es problema de ellos, no tuyo. Vuelve a intentarlo más tarde |

```{tip}
El primer dígito te dice a quién culpar: `2xx` éxito, `4xx` error tuyo, `5xx` error de ellos.
```

## Instalar requests

Las herramientas integradas de Python para HTTP son torpes. Todo el mundo usa en su lugar la biblioteca `requests`.

```bash
pip install requests --break-system-packages
```

```python
import requests
```

## Tu primera petición

Empezaremos con **JSONPlaceholder**, una API gratuita para practicar que no necesita clave ni registro.

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

print(response.status_code)   # 200
print(response.json())        # un diccionario de Python
```

Ese es todo el patrón. `requests.get()` va y trae; `.json()` convierte el cuerpo de la respuesta en un diccionario o una lista de Python, con los que ya sabes trabajar.

## Leer la respuesta

El objeto respuesta trae más que los datos:

```python
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

response.status_code   # 200: el código numérico
response.ok            # True si el estado es menor que 400
response.text          # el cuerpo en bruto, como cadena
response.json()        # el cuerpo convertido en objetos de Python
response.headers       # diccionario con los encabezados de la respuesta
response.url           # la URL completa que realmente se pidió
```

**Revisa siempre antes de analizar.** Una página 404 no es JSON, y `.json()` lanzará un error con ella:

```python
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

if response.ok:
    data = response.json()
    print(data["title"])
else:
    print(f"Request failed with status {response.status_code}")
```

## Parámetros de consulta

La mayoría de las API te permiten acotar lo que pides. Podrías pegar los valores en la URL a mano:

```python
# Funciona, pero es frágil: los espacios y los caracteres especiales la rompen
url = "https://jsonplaceholder.typicode.com/posts?userId=1"
response = requests.get(url)
```

Mejor: dale a `requests` un diccionario y deja que construya la URL.

```python
params = {"userId": 1}

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params=params
)

print(response.url)   # https://jsonplaceholder.typicode.com/posts?userId=1
print(len(response.json()))   # 10 publicaciones del usuario 1
```

```{important}
Usa `params=` en lugar de construir tú las cadenas de la URL. `requests` se encarga de la codificación (espacios, signos &, caracteres con acento), que de otro modo estropearía tu petición sin avisar.
```

## Trabajar con el JSON que recibes

Las respuestas de las API son diccionarios y listas anidados unos dentro de otros. Todo lo que aprendiste en las semanas 6 y 7 se aplica directamente.

```python
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
user = response.json()

# Valores del nivel superior
print(user["name"])            # Leanne Graham
print(user["email"])           # Sincere@april.biz

# Diccionario anidado
print(user["address"]["city"])          # Gwenborough
print(user["company"]["name"])          # Romaguera-Crona
```

Cuando la respuesta es una **lista**, recórrela con un bucle:

```python
response = requests.get("https://jsonplaceholder.typicode.com/posts")
posts = response.json()

print(f"Got {len(posts)} posts")

for post in posts[:5]:
    print(f"#{post['id']}: {post['title']}")
```

### Cuando no conoces la forma

Imprime las claves antes de adivinarlas:

```python
data = response.json()

print(type(data))       # ¿diccionario o lista?
if isinstance(data, dict):
    print(data.keys())  # ¿qué campos existen?
else:
    print(data[0].keys())   # ¿qué campos tiene cada elemento?
```

```{tip}
`import json` y luego `print(json.dumps(data, indent=2))` imprime el JSON anidado con una forma legible e indentada. Es la forma más rápida de entender una respuesta desconocida.
```

## Claves de API y autenticación

Muchas API útiles quieren saber quién llama. Te dan una **clave**: una cadena larga que identifica tu cuenta.

Dos formas comunes de enviarla:

```python
# Como parámetro de consulta
params = {"q": "Chicago", "appid": API_KEY}
response = requests.get(url, params=params)

# Como encabezado (más común en las API recientes)
headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)
```

```{warning}
**Nunca pegues una clave de API en código que subas a GitHub.** Hay bots que buscan claves en los repositorios públicos a los pocos minutos de cada cambio, y tú eres responsable de lo que se cobre a tu cuenta.
```

Mantén la clave fuera de tu código, en una variable de entorno:

```python
import os
import requests

API_KEY = os.environ.get("WEATHER_API_KEY")

if not API_KEY:
    print("Set WEATHER_API_KEY before running this script")
else:
    response = requests.get(url, params={"appid": API_KEY})
```

Defínela en tu terminal antes de ejecutar:

```bash
export WEATHER_API_KEY="your-key-here"     # macOS / Linux
setx WEATHER_API_KEY "your-key-here"       # Windows
```

## Errores, tiempos de espera y fallos

Tu código de lectura de archivos de la semana 9 fallaba por una sola razón: el archivo no estaba. El código de red falla por muchas más: se cae el wifi, el servidor no funciona, la respuesta tarda una eternidad, el JSON viene mal formado.

```python
import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=5                       # date por vencido a los 5 segundos
    )
    response.raise_for_status()         # convierte los 4xx/5xx en una excepción
    data = response.json()
    print(data["title"])

except requests.exceptions.Timeout:
    print("The server took too long to answer.")

except requests.exceptions.ConnectionError:
    print("Couldn't reach the server — check your internet connection.")

except requests.exceptions.HTTPError as e:
    print(f"The server returned an error: {e}")

except ValueError:
    print("The response wasn't valid JSON.")
```

```{important}
**Pasa siempre `timeout=`.** Sin él, una petición puede quedarse colgada indefinidamente y tu programa simplemente se detiene, sin error y sin salida.
```

## Límites de uso y ser un buen ciudadano

Las API las mantienen personas que pagan servidores. Bombardear una con mil peticiones por segundo es de mala educación, y hará que te bloqueen.

```python
import requests
import time

user_ids = [1, 2, 3, 4, 5]
users = []

for user_id in user_ids:
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    if response.ok:
        users.append(response.json())
    time.sleep(0.5)      # pausa de medio segundo entre llamadas

print(f"Fetched {len(users)} users")
```

Tres hábitos que vale la pena formar:

- **Haz pausas entre peticiones** dentro de un bucle: `time.sleep()` no te cuesta nada
- **Guarda lo que obtienes** en un archivo, para que volver a ejecutar tu análisis no vuelva a llamar a la API
- **Lee en la documentación el límite de uso** antes de escribir el bucle, no después de recibir un `429`

## Ejemplos prácticos

### Ejemplo 1: el clima en vivo, sin clave de API

[Open-Meteo](https://open-meteo.com/) es una API del clima gratuita que no requiere registro: buena para el trabajo de clase.

```python
import requests

def get_current_weather(latitude, longitude):
    """Return the current temperature and wind speed for a location."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "temperature_unit": "fahrenheit"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return f"Could not get weather: {e}"

    current = response.json()["current"]
    return f"{current['temperature_2m']}°F, wind {current['wind_speed_10m']} mph"

# River Forest, Illinois
print(get_current_weather(41.90, -87.81))
```

### Ejemplo 2: obtener, filtrar, informar

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=5)
response.raise_for_status()
posts = response.json()

# ¿Qué usuarios escriben más?
counts = {}
for post in posts:
    author = post["userId"]
    counts[author] = counts.get(author, 0) + 1

for author, total in sorted(counts.items(), key=lambda pair: pair[1], reverse=True):
    print(f"User {author}: {total} posts")
```

### Ejemplo 3: datos de una API en un CSV

Aquí es donde se encuentran la semana 9 y la semana 10: obtienes datos en vivo y luego los guardas para analizarlos más tarde sin volver a llamar a la API.

```python
import requests
import csv

response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5)
response.raise_for_status()
users = response.json()

with open("users.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name", "email", "city"])
    writer.writeheader()

    for user in users:
        writer.writerow({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"]
        })

print(f"Saved {len(users)} users to users.csv")
```

## Errores comunes

| Error | Qué pasa | Solución |
|---------|--------------|-----|
| Llamar a `.json()` sin revisar el estado | `JSONDecodeError` con una página de error | Revisa primero `response.ok` |
| No poner `timeout=` | El programa se cuelga para siempre | Pasa siempre un tiempo de espera |
| Construir URL con `+` y f-strings | Se rompe con espacios y símbolos | Usa `params=` |
| Escribir la clave de API en el código | La clave se filtra al subir a GitHub | Léela de una variable de entorno |
| Hacer bucles sin pausas | Te limitan y luego te bloquean | `time.sleep()` entre llamadas |
| Adivinar las claves de la respuesta | `KeyError` | Imprime primero las claves |

## Dónde encontrar API para practicar

Estas no necesitan clave y es seguro experimentar con ellas:

- **[JSONPlaceholder](https://jsonplaceholder.typicode.com/)**: publicaciones, usuarios y comentarios falsos; perfecta para practicar
- **[Open-Meteo](https://open-meteo.com/)**: datos reales del clima y pronósticos
- **[REST Countries](https://restcountries.com/)**: población, moneda e idiomas de cada país
- **[Open Library](https://openlibrary.org/developers/api)**: registros de libros por ISBN, título y autor
- **[CoinGecko](https://www.coingecko.com/en/api)**: precios de criptomonedas

```{tip}
Vale la pena que cualquiera que estudie en un programa de información mire la API de Open Library: devuelve registros bibliográficos reales, el mismo tipo de metadatos estructurados que encontrarás en el trabajo de catalogación.
```

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA escribe código de API con mucha seguridad, a veces con direcciones o campos JSON que no existen, y a menudo con la clave de API escrita directamente en el código.

**Lo que necesitas saber para revisarlas.** Cómo leer la documentación de una API, cómo examinar el JSON que realmente recibes y dónde van las claves (en variables de entorno, no en el código).

**Pruébalo.** Pídele a una IA código que obtenga la temperatura actual de Open-Meteo. Compara su URL y los nombres de los campos con la respuesta que recibes, y fíjate en dónde pondría una clave. (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **API**: un programa al que puedes pedirle datos por internet  
✅ **requests.get()**: obtiene una URL; `params=` para las cadenas de consulta  
✅ **response.ok / .status_code**: revisa antes de analizar  
✅ **response.json()**: convierte el cuerpo en diccionarios y listas  
✅ **timeout= y try/except**: las redes fallan; prepárate para ello  
✅ **Claves de API**: en variables de entorno, nunca escritas en el código  
✅ **time.sleep()**: haz pausas entre llamadas y guarda lo que obtienes

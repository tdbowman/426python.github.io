# Glosario

Los términos que usa este libro, en lenguaje sencillo. Los términos se dejan en inglés, tal como aparecen en el código y la documentación. Si un término se presenta en una
semana concreta, se indica esa semana para que puedas volver a verlo en contexto.

```{glossary}
`__init__`
: El método que Python ejecuta automáticamente cuando creas un objeto. Su trabajo es
  preparar el estado inicial del objeto. También se llama *constructor*. (Semana 12)

`__str__`
: El método que indica cómo debe verse tu objeto al imprimirlo. Sin él
  obtienes `<object at 0x7f...>`; con él obtienes algo legible. (Semana 12)

accumulator
: Acumulador. Una variable que va reuniendo un resultado dentro de un bucle: un total, una cuenta, el
  más largo hasta ahora. Prepárala *antes* del bucle y súmale *dentro*. (Semana 5)

argument
: Argumento. El valor concreto que le pasas a una función cuando la llamas. En
  `calculate_fine(12)`, `12` es el argumento. Compara con {term}`parameter`. (Semana 4)

API
: Interfaz de programación de aplicaciones (*Application Programming Interface*). Una puerta que un programa abre para que otros
  programas le pidan cosas. Una API *web* es una URL que devuelve datos,
  normalmente {term}`JSON`, en lugar de una página web. (Semana 10)

attribute
: Atributo. Un dato asociado a un objeto, al que se llega con un punto: `book.title`. Un
  atributo de *instancia* pertenece a un objeto; un atributo de *clase* lo comparten
  todos los objetos de esa clase. (Semana 12)

boolean
: Booleano. Un valor que es `True` o `False`. Cada comparación produce uno, y
  cada decisión que toma un programa se apoya en uno. (Semana 2)

break
: Una sentencia que detiene un bucle de inmediato y continúa después de él. Compara con
  {term}`continue`. (Semana 5)

bug
: Error. Un comportamiento que no pretendías. No es una falta moral: es la condición normal del
  software que funciona.

class
: Clase. Un plano para construir objetos: lo que saben y lo que pueden hacer. `Book`
  es una clase; un libro en particular es un {term}`object`. (Semana 12)

comment
: Comentario. Texto de un programa que Python ignora, marcado con `#`. Los buenos comentarios explican
  el *porqué*, no el *qué*. (Semana 1)

comprehension
: Comprensión. Una forma compacta de construir una lista o un diccionario a partir de otra colección:
  `[title for title, count in circulation if count > 40]`. (Semanas 6–7)

composition
: Composición. Construir una clase que *contiene* otros objetos: una `Library` **tiene** materiales. La
  alternativa habitual a la {term}`inheritance`, y con más frecuencia la acertada.
  (Semana 12)

constructor
: Consulta `__init__`, arriba.

continue
: Una sentencia que se salta el resto de la vuelta actual del bucle y pasa al
  siguiente elemento. Compara con {term}`break`. (Semana 5)

CSV
: Valores separados por comas (*Comma-Separated Values*). Una tabla en texto plano, un registro por línea. Usa el módulo
  `csv` de Python en lugar de dividir por comas tú mismo: los datos reales contienen
  comas. (Semana 9)

cursor
: En el trabajo con bases de datos, el objeto con el que ejecutas las sentencias SQL y del que recuperas los resultados.
  (Semana 11)

dictionary
: Diccionario. Una colección de pares clave–valor, escrita entre llaves. Es buena para *buscar*:
  dame el valor guardado bajo esta clave. (Semana 7)

docstring
: Una cadena en la primera línea de una función o clase que dice lo que hace.
  `help()` te la vuelve a leer. (Semana 4)

dunder method
: Método dunder. Un método cuyo nombre va entre dobles guiones bajos, como `__init__` o
  `__str__`. Conectan tu clase con la sintaxis integrada de Python. (Semana 12)

encapsulation
: Encapsulamiento. Mantener privado el interior de un objeto para que el código de fuera no pueda dejarlo en un
  estado no válido. En Python esto es una convención (un guion bajo al principio) más
  {term}`property`. (Semana 12)

exception
: Excepción. La forma que tiene Python de avisar que algo salió mal. Atrapa las que puedas
  manejar con `try` / `except`; deja que las demás detengan el programa con ruido. (Semana 9)

f-string
: Una cadena con el prefijo `f` en la que las `{expresiones}` dentro de las llaves se
  evalúan y se insertan: `f"{name} owes ${fine:.2f}"`. (Semana 1)

float
: Un número con punto decimal. (Semana 2)

function
: Función. Una tarea con nombre que puedes llamar más de una vez. Se define con `def`. (Semana 4)

GitHub
: Un sitio web que aloja repositorios de Git. Donde guardarás tu código, y donde
  vive este libro.

immutable
: Inmutable. No se puede cambiar después de crearse. Las cadenas y las {term}`tuple` son inmutables;
  las listas y los diccionarios no. (Semana 6)

indentation
: Sangría. Los espacios al principio de la línea que le dicen a Python qué sentencias van dentro de un `if`, un
  bucle o una función. En Python esto es sintaxis, no estilo. (Semana 2)

index
: Índice. La posición de un elemento en una secuencia, contando desde **0**. `titles[0]` es el
  primer título. (Semana 3)

inheritance
: Herencia. Definir una clase que parte de otra clase y sobrescribe solo lo que
  cambia: un `DVD` **es un** `LibraryItem`. (Semana 12)

int
: Un número entero, positivo o negativo. (Semana 2)

iterate
: Iterar. Recorrer los elementos de una colección uno a uno, normalmente con un bucle `for`.
  (Semana 5)

JSON
: Notación de objetos de JavaScript (*JavaScript Object Notation*). El formato de texto habitual para los datos que pasan entre
  programas. Una vez analizado, son simplemente diccionarios y listas de Python. (Semanas 10–11)

Jupyter Notebook
: Un documento que mezcla texto, código y la salida del código. Es en lo que está escrita la mayor parte de este
  libro.

key
: Clave. El nombre con el que buscas algo en un {term}`dictionary`. (Semana 7)

library
: Biblioteca. Un conjunto de código que escribió otra persona y que puedes usar: `requests`, `pandas`,
  `csv`. También se llama paquete o, de forma imprecisa, {term}`module`.

list
: Lista. Una colección ordenada y modificable, escrita entre corchetes. (Semana 6)

loop
: Bucle. Una construcción que repite trabajo. `for` cuando sabes qué vas a recorrer,
  `while` cuando solo sabes cuándo detenerte. (Semana 5)

method
: Método. Una {term}`function` que pertenece a una clase y recibe el objeto como `self`.
  (Semana 12)

module
: Módulo. Un archivo `.py` cuyo contenido puedes importar (`import`) en otro programa. (Semana 8)

mutable
: Se puede cambiar después de crearse. Las listas y los diccionarios son mutables.
  Compara con {term}`immutable`. (Semana 6)

object
: Objeto. Algo concreto construido a partir de una {term}`class`, con sus propios datos. (Semana 12)

operator
: Operador. Un símbolo que hace algo con los valores: `+ - * / // % ** == != < > and or not`.
  (Semana 2)

parameter
: Parámetro. El nombre que una función le da a un valor que espera recibir. En
  `def calculate_fine(days_overdue):`, `days_overdue` es el parámetro. Compara con
  {term}`argument`. (Semana 4)

parse
: Analizar. Leer texto en algún formato y convertirlo en datos estructurados con los que puedes trabajar;
  por ejemplo, convertir una cadena JSON en un diccionario. (Semana 10)

placeholder
: Marcador de posición. En SQL, los signos `?` o `%s` que permiten que el controlador de la base de datos inserte los valores
  de forma segura. Construir SQL con f-strings en su lugar es como ocurre la inyección de SQL.
  (Semana 11)

polymorphism
: Polimorfismo. Clases distintas que responden a la misma llamada de método a su manera, de modo que el código
  que las usa no necesita saber cuál es cuál. (Semana 12)

property
: Propiedad. Un método que se comporta como un atributo y te permite validar al asignar o
  calcular un valor cuando se pide. (Semana 12)

REST
: Un estilo común para las API web: URL direccionables, métodos HTTP estándar y datos
  que entran y salen. (Semana 10)

return
: Lo que una función le devuelve a quien la llamó. Una función que solo hace `print`
  devuelve `None`, una distinción que confunde a casi todo el mundo alguna vez. (Semana 4)

scope
: Ámbito. Dónde es visible un nombre. Los nombres creados dentro de una función solo viven allí.
  (Semana 4)

self
: El primer parámetro de todo método: una referencia al objeto sobre el que se llamó el
  método. (Semana 12)

sense-think-act
: Percibir, pensar, actuar. El bucle de control que está en el corazón de la robótica: leer los sensores, decidir, hacer una
  cosa y repetir. (Semanas 13–14)

slice
: Rebanada. Una sección de una secuencia, escrita `thing[start:stop]`. El inicio se incluye,
  el final no. (Semanas 3, 6)

snake_case
: La convención de nombres de Python: palabras en minúscula unidas por guiones bajos, como en
  `days_overdue`. (Semana 1)

SQL
: Lenguaje de consulta estructurado (*Structured Query Language*). La forma de pedirle cosas a una base de datos relacional.
  (Semana 11)

status code
: Código de estado. El número que devuelve un servidor web para decir cómo fue una solicitud. `200` éxito,
  `404` no encontrado, `429` más despacio, `500` problema del servidor. (Semana 10)

string
: Cadena. Texto, escrito entre comillas. (Semana 1)

syntax
: Sintaxis. La gramática del lenguaje: las reglas sobre lo que cuenta como Python válido. Un
  `SyntaxError` significa que Python ni siquiera pudo leer tu código, y mucho menos ejecutarlo.
  (Semana 2)

traceback
: El bloque de texto que Python imprime cuando una excepción no se atrapa. Léelo de
  **abajo hacia arriba**: la última línea nombra el error y las de arriba muestran cómo
  llegaste ahí.

tuple
: Tupla. Una colección ordenada que no se puede cambiar, escrita entre paréntesis.
  Adecuada para registros fijos como `("Dune", 42)`. (Semana 6)

type
: Tipo. Qué clase de valor es algo: `int`, `float`, `str`, `bool`, `list`,
  `dict`. `type(value)` te lo dice. (Semana 2)

variable
: Un nombre que apunta a un valor. (Semana 1)

with statement
: Sentencia with. La construcción que abre un recurso y garantiza que se cierre, aunque
  ocurra un error: `with open("data.txt") as file:`. Úsala siempre con los archivos.
  (Semana 9)
```

---

## Una nota sobre buscar las cosas

Nadie memoriza todo esto. Los programadores profesionales buscan la sintaxis constantemente:
la habilidad está en saber *qué* buscar y *dónde*, no en tenerlo todo en la
cabeza.

Cuando te atasques, en este orden:

1. **Lee el mensaje de error.** Primero la última línea. Normalmente nombra el problema.
2. **Revisa este glosario** para el término que recuerdas a medias.
3. **Revisa la [documentación oficial](https://docs.python.org/es/3/)** para saber qué hace
   realmente una función.
4. **Pregunta.** El foro de discusión, las horas de consulta, un compañero de clase.

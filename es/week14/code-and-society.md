# ¿A quién sirve tu código? Python, equidad y justicia

Durante todo el semestre has escrito programas que toman decisiones: un `if` que bloquea un carné de biblioteca, un bucle que suma multas, una función que limpia nombres, un robot que decide si avanzar. Cada una de esas decisiones fue una elección de quien programó. Este capítulo pregunta qué les hacen esas elecciones a las personas y te da algunos hábitos para escribir código que sirva a todas las personas a las que afecta.

Nada de esto necesita Python nuevo. Todo lo de abajo usa herramientas que ya conoces: cadenas, sentencias `if`, listas, diccionarios, bucles y funciones. Ejecuta tú cada ejemplo, en Jupyter o en Colab.

```{admonition} La gran idea
:class: important
El código aplica la misma regla a todo el mundo, muy rápido y de forma muy constante. Precisamente por eso, una pequeña elección injusta en el código puede afectar a miles de personas antes de que alguien lo note.
```

## 1. Quién cabe en el formulario

Los programas deciden qué cuenta como una entrada válida. Aquí hay una comprobación de nombres que parece razonable:

```python
def is_valid_name(name):
    """A 'reasonable' check: letters only, at least two characters."""
    return name.isalpha() and len(name) >= 2

names = ["Alice", "O'Neil", "José", "Mary-Kate", "Nguyễn", "Li", "Van der Berg", "X"]

for name in names:
    print(f"{name:15} {'accepted' if is_valid_name(name) else 'REJECTED'}")
```

Ejecútala. `O'Neil`, `Mary-Kate` y `Van der Berg` se rechazan porque los apóstrofos, los guiones y los espacios no son letras, y `X` se rechaza por tener un solo carácter. Hay personas reales con todos esos nombres. Un usuario que no puede registrarse porque el formulario rechaza su nombre simplemente no obtiene un carné de biblioteca.

Una comprobación más justa pide solo lo que el programa realmente necesita:

```python
def is_valid_name(name):
    """Accept any name that isn't blank. Store it exactly as the person typed it."""
    return name.strip() != ""

for name in names:
    print(f"{name:15} {'accepted' if is_valid_name(name) else 'REJECTED'}")
```

La misma idea se aplica a cada campo que exiges. Si tu programa exige una dirección de domicilio, ¿quién no tiene una? Si exige un número de teléfono, un correo electrónico o un segundo nombre, ¿a quién deja fuera? Cada campo obligatorio afirma que *todo el mundo* tiene esa cosa.

```{tip}
Guarda los nombres exactamente como la gente los escribe, y no los "arregles" con `.title()` ni `.upper()`. La comprobación de IA de la semana 3 muestra lo que `.title()` le hace a "McDonald".
```

### Categorías

Cuando un programa ofrece una lista fija de opciones, la lista decide quién encaja:

```python
GENDER_OPTIONS = ["Male", "Female"]   # ¿quién no puede responder esto con honestidad?

def record_gender(choice):
    if choice not in GENDER_OPTIONS:
        raise ValueError(f"'{choice}' is not an allowed option")
    return choice

try:
    record_gender("Nonbinary")
except ValueError as error:
    print("Error:", error)
```

Antes de escribir una lista de categorías, hazte dos preguntas: ¿el programa necesita esta información en absoluto? Y si la necesita, ¿la gente puede describirse con sus propias palabras?

## 2. Los promedios esconden brechas

En la semana 7 aprendiste a contar con diccionarios. Aquí hay datos de circulación de un pequeño sistema de bibliotecas:

```python
loans = [
    {"branch": "Main",      "patrons": 4200, "loans": 21000},
    {"branch": "Northside", "patrons": 3100, "loans": 14900},
    {"branch": "Riverside", "patrons": 2600, "loans": 11300},
    {"branch": "Southside", "patrons": 1900, "loans":  3400},
]

total_loans = sum(b["loans"] for b in loans)
total_patrons = sum(b["patrons"] for b in loans)
print(f"System-wide: {total_loans / total_patrons:.1f} loans per patron")
```

Unos 4.3 préstamos por usuario suena bien. Ahora desglosa el número por sucursal, el hábito que se llama **desagregación**:

```python
for b in loans:
    per_patron = b["loans"] / b["patrons"]
    flag = "  <-- far below the rest" if per_patron < 3 else ""
    print(f"{b['branch']:10} {per_patron:4.1f} loans per patron{flag}")
```

Los usuarios de Southside piden prestado mucho menos. El promedio único lo escondía por completo. El número por sí solo no te dice *por qué* (¿menos horas de apertura?, ¿una colección más pequeña?, ¿multas que alejan a la gente?), pero te dice dónde buscar. Un patrón no es una causa; es una pregunta que vale la pena hacer.

## 3. Reglas que clasifican a las personas

Las políticas se convierten en código, y el código las aplica sin excepciones. Aquí hay una regla de multas como las que antes usaban muchas bibliotecas:

```python
def can_borrow(fines_owed, limit=10.00):
    return fines_owed < limit

patrons = {"Ana": 0.00, "Ben": 12.50, "Chloe": 4.75, "Dev": 25.00}

for name, owed in patrons.items():
    print(f"{name:6} owes ${owed:5.2f}  can borrow: {can_borrow(owed)}")
```

La regla es la misma para todo el mundo, pero sus efectos no lo son. Una multa de $12.50 es una pequeña molestia para una familia y una barrera real para otra, y un carné bloqueado a menudo significa que los niños también dejan de pedir libros. Por eso, en 2019 la American Library Association calificó las multas como una forma de desigualdad social, y desde entonces muchas bibliotecas las han eliminado.

La lección para quien programa: cuando escribas una regla en el código, pregúntate sobre quién cae con más fuerza. Tratar a todo el mundo igual no siempre es tratar a todo el mundo con justicia.

## 4. Sesgo en los datos y los algoritmos

Los programas que aprenden de datos pasados repiten los patrones que hay en ellos. Aquí hay una pequeña función de "recomendado para ti" que sugiere los títulos más prestados:

```python
from collections import Counter

history = (["Popular Thriller"] * 40 + ["Celebrity Memoir"] * 30 +
           ["Bilingual Picture Book"] * 6 + ["Local History of Southside"] * 3)

counts = Counter(history)
print("Recommended for you:", [title for title, n in counts.most_common(2)])
```

Los libros populares se recomiendan, así que se prestan más, así que se recomiendan más. El libro ilustrado bilingüe y la historia local quizá nunca aparezcan, ni siquiera para los usuarios que más los valorarían. Nadie escribió "ignora Southside" en el código; lo hicieron los datos.

Ten cuidado también con las **variables sustitutas** (*proxy variables*). Un programa que nunca ve la raza ni los ingresos aun así puede clasificar a las personas según ellos a través de un código postal, una sucursal o una preferencia de idioma.

## 5. Acceso: quién puede usar lo que construyes

¿Quién puede usar tu programa? Piensa en el robot de biblioteca de las semanas 13 y 14:

- Un robot que solo responde a una pantalla táctil excluye a los usuarios que no pueden verla o no pueden alcanzarla.
- Un robot que solo habla inglés excluye a los usuarios que no lo hablan.
- Un cuaderno que solo funciona en una laptop potente excluye a los estudiantes que no tienen una. (Esa es una de las razones por las que los cuadernos de este libro también funcionan en Google Colab.)

Las pequeñas elecciones en tu propio código ayudan. Imprime mensajes que tengan sentido cuando un lector de pantalla los lee en voz alta. No uses el color como única señal. Y cuando tu programa informe algo, explícalo con palabras, como el robot del proyecto final de la semana 14 registra *por qué* hizo cada cosa.

## 6. Privacidad: lo que recuerda tu programa

En la semana 9 aprendiste a escribir registros en archivos. Mira lo que guarda este registro:

```python
checkouts = [("Ana", "Managing Anxiety"), ("Ben", "Learning English"), ("Ana", "Divorce and You")]

with open("checkout_log.txt", "w", encoding="utf-8") as log:
    for patron, title in checkouts:
        log.write(f"{patron} borrowed {title}\n")

print(open("checkout_log.txt", encoding="utf-8").read())
```

Ese archivo revela lo que la gente lee, y los registros de lectura pueden revelar asuntos de salud, inmigración, familia y dinero. En Illinois, los registros de inscripción y de circulación de las bibliotecas son confidenciales por ley. Un registro más seguro guarda solo lo que el programa necesita:

```python
from collections import Counter

topic_counts = Counter(title for _, title in checkouts)

with open("checkout_summary.txt", "w", encoding="utf-8") as log:
    for title, n in topic_counts.items():
        log.write(f"{title}: {n}\n")   # solo conteos, sin nombres

print(open("checkout_summary.txt", encoding="utf-8").read())
```

Recoge menos, guárdalo menos tiempo y nunca relaciones a una persona con lo que lee, salvo que el trabajo realmente lo necesite.

## Diseñar para la justicia: una lista de comprobación

Antes de dar un programa por terminado, pregúntate:

1. **¿Quién encaja?** ¿Qué nombres, direcciones e identidades reales rechazarían mis comprobaciones de entrada?
2. **¿Quién falta?** ¿De quién no hay datos en mi conjunto de datos, y qué hará mi programa con esas personas?
3. **¿A quién afecta más?** ¿Una regla que trata a todo el mundo igual cae con más fuerza sobre algunas personas?
4. **¿Qué esconde el promedio?** ¿Desglosé mis resultados por grupo?
5. **¿Quién puede usarlo?** ¿Funciona sin pantalla táctil, sin inglés, sin una laptop rápida?
6. **¿Qué recuerda?** ¿Guardo más información sobre las personas de la que el programa necesita?

## Comprueba lo que entendiste

1. Reescribe `is_valid_name()` para que también rechace los nombres de más de 100 caracteres. ¿Hay alguien a quien aún podría excluir? Explícalo.
2. Agrega una quinta sucursal a la lista `loans` con 800 usuarios y 3,900 préstamos. ¿Cómo cambia el promedio de todo el sistema, y qué muestra el desglose por sucursal?
3. Cambia la regla de multas para que los usuarios menores de 18 años nunca queden bloqueados. Luego explica una razón por la que una biblioteca podría preferir eliminar las multas por completo.
4. Aplica la lista de comprobación al robot de tu proyecto final de la semana 14. ¿Qué pregunta fue la más difícil de responder?

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** Los sistemas de IA recomiendan, clasifican y deciden cosas sobre las personas, y aprenden los patrones, incluidos los injustos, de los datos con los que se entrenaron.

**Lo que necesitas saber para revisarlas.** Todo lo de este capítulo: quién encaja en las reglas de entrada, qué esconde el promedio, sobre quién cae con más fuerza una regla y qué recuerda el programa.

**Pruébalo.** Pídele a una IA que escriba un validador para el formulario de inscripción de un carné de biblioteca. Ejecútalo con los ocho nombres de la sección 1. ¿A quién rechazó? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Lecturas opcionales

- American Library Association. (2019). *Resolution on monetary library fines as a form of social inequity.*
- Benjamin, R. (2019). *Race after technology: Abolitionist tools for the New Jim Code.* Polity.
- Buolamwini, J., & Gebru, T. (2018). Gender shades: Intersectional accuracy disparities in commercial gender classification. *Proceedings of Machine Learning Research, 81*, 77–91.
- D'Ignazio, C., & Klein, L. F. (2020). *Data feminism.* MIT Press. Gratis en línea en [data-feminism.mitpress.mit.edu](https://data-feminism.mitpress.mit.edu/) (en inglés)
- Eubanks, V. (2018). *Automating inequality: How high-tech tools profile, police, and punish the poor.* St. Martin's Press.
- McKenzie, P. (2010). *Falsehoods programmers believe about names.* [kalzumeus.com](https://www.kalzumeus.com/2010/06/17/falsehoods-programmers-believe-about-names/) (en inglés)
- Noble, S. U. (2018). *Algorithms of oppression: How search engines reinforce racism.* NYU Press.

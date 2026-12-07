# Semana 12: Programación orientada a objetos (POO)

## Descripción general

¡Te damos la bienvenida a la semana 12! La programación orientada a objetos (POO) es un paradigma de programación potente que te permite organizar el código en torno a objetos y clases.

## Mira: clases y objetos

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week12.html
:width: 100%
:label: week12-animation

**Animación de la semana 12 (1:00).** De los diccionarios a los planos: datos y comportamiento juntos. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Un dict como registro**

- Hasta ahora, un libro ha sido un diccionario.
- Sencillo y flexible.
- Ahora, un error de dedo: lons en lugar de loans.
- ¡Ningún error! El diccionario simplemente agrega una clave nueva. loans sigue en 42, y el error se esconde. Nada dice qué debe contener un libro.

**Una clase como plano**

- Una clase es un plano. Book define lo que tiene todo libro (title, on_shelf) y lo que puede hacer (check_out), todo en un solo lugar.

**Crea objetos**

- `Book("Dune")` crea un objeto y ejecuta `__init__`. self es el objeto nuevo, así que self.title = title guarda 'Dune' en él.
- beloved es un segundo objeto del mismo plano, con sus propios datos aparte.
- `dune.check_out()` ejecuta el método con self = dune, así que solo el on_shelf de dune pasa a False.
- beloved no se toca. Cada objeto conserva su propio estado.

**Idea clave:** una clase es un plano. Cada objeto tiene su propio estado. `__init__` pone los atributos iniciales de un objeto, self significa "este objeto en particular" y un método como `check_out()` cambia solo el objeto sobre el que se llama.
:::

## Objetivos de aprendizaje

- Comprender los conceptos de la POO (clases, objetos, herencia)
- Crear clases y objetos
- Usar atributos y métodos
- Comprender `__init__` y `self`
- Implementar la herencia
- Usar los principios del encapsulamiento
- Aplicar la POO a problemas reales
- *(Opcional, para la tarea 3)* Explicar cómo funciona la generación aumentada por recuperación (RAG) y construir un pequeño sistema RAG

## Temas

1. **Clases y objetos**
   - ¿Qué son las clases?
   - Crear clases
   - Crear instancias de objetos
   - Clase frente a instancia

2. **Atributos y métodos**
   - Atributos de instancia
   - Atributos de clase
   - Métodos de instancia
   - El constructor `__init__`

3. **Métodos especiales**
   - `__str__` y `__repr__`
   - `__len__`, `__eq__`
   - Métodos mágicos

4. **Herencia**
   - Clases padre e hija
   - Sobrescribir métodos
   - La función `super()`
   - Herencia múltiple

5. **Encapsulamiento**
   - Atributos privados
   - Métodos getter y setter
   - Decoradores de propiedades

6. **Opcional: generación aumentada por recuperación** ([RAG, paso a paso](rag-step-by-step.ipynb))
   - Dividir documentos en fragmentos y convertir el texto en vectores
   - Búsqueda por similitud y construcción de un prompt
   - Evaluar la recuperación con honestidad; LangChain, Chroma y HuggingFace

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Tarea 3** *(opcional, con puntos extra)*: construir un modelo de IA sencillo (se asigna esta semana y se entrega en la semana 13). El capítulo opcional [Generación aumentada por recuperación, paso a paso](rag-step-by-step.ipynb) te guía por ella.
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatorias:**
- Por definir

---

## Guía rápida de POO

### Crear una clase

```python
class Dog:
    # Atributo de clase
    species = "Canis familiaris"
    
    # Constructor
    def __init__(self, name, age):
        # Atributos de instancia
        self.name = name
        self.age = age
    
    # Método de instancia
    def bark(self):
        return f"{self.name} says Woof!"
    
    def description(self):
        return f"{self.name} is {self.age} years old"

# Crea objetos
buddy = Dog("Buddy", 3)
max_dog = Dog("Max", 5)

# Usa los métodos
print(buddy.bark())  # "Buddy says Woof!"
print(buddy.description())  # "Buddy is 3 years old"
print(buddy.species)  # "Canis familiaris"
```

### El método __str__

```python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year})"

book = Book("1984", "George Orwell", 1949)
print(book)  # '1984' by George Orwell (1949)
```

### Herencia

```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.speak())  # "Buddy says Woof!"
print(cat.speak())  # "Whiskers says Meow!"
```

### Usar super()

```python
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info(self):
        return f"{self.brand} {self.model}"

class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        self.doors = doors
    
    def info(self):
        base_info = super().info()
        return f"{base_info} with {self.doors} doors"

car = Car("Toyota", "Camry", 4)
print(car.info())  # "Toyota Camry with 4 doors"
```

### Ejemplo práctico: una cuenta bancaria

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited ${amount}")
            return True
        return False
    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrew ${amount}")
            return True
        return False
    
    def get_balance(self):
        return self.balance
    
    def __str__(self):
        return f"Account({self.owner}): ${self.balance:.2f}"

# Úsalo
account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)
print(account)  # "Account(Alice): $1300.00"
print(f"Balance: ${account.get_balance()}")
```

### Encapsulamiento con propiedades

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5/9

# Úsalo
temp = Temperature(25)
print(temp.celsius)     # 25
print(temp.fahrenheit)  # 77.0

temp.fahrenheit = 86
print(temp.celsius)     # 30.0
```

## Cuándo usar la POO

Usa clases cuando:
- Tienes datos con comportamientos relacionados
- Necesitas varias instancias de algo
- Quieres organizar código complejo
- Modelas entidades del mundo real

Ejemplos:
- Cuentas de usuario
- Productos de un inventario
- Personajes de un juego
- Registros de una base de datos
- Componentes de una interfaz

## 🤖 Primero los fundamentos: la IA y esta semana

La IA genera clases rápidamente, a veces más de las que necesitas. Saber para qué sirven los objetos es la forma de juzgar si una clase ayuda. Los capítulos de esta semana terminan con una **comprobación de IA**.

## Resumen

✅ **Clases**: planos para crear objetos  
✅ **Objetos**: instancias de las clases  
✅ **`__init__`**: el método constructor  
✅ **self**: referencia a la instancia actual  
✅ **Herencia**: reutiliza y amplía clases  
✅ **Encapsulamiento**: oculta los detalles de la implementación  

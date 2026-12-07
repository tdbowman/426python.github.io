# Week 7: Dictionaries

## Descripción general

Welcome to Week 7! Dictionaries are one of Python's most powerful data structures. They let you store data as key-value pairs, making it easy to organize and retrieve information efficiently.

```{important}
**MIDTERM EXAM THIS WEEK!** 
Be prepared to demonstrate your understanding of concepts from Weeks 1-6.
```

## Watch: Dictionaries

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week07.html
:width: 100%
:label: week07-animation

**Week 7 animation (1:04).** Looking things up by name instead of by position. Watch the code on the left, and what Python stores and prints on the right. Pause anytime.
:::

:::{dropdown} Versión en texto de la animación
**Count checkouts**

- A dictionary stores key: value pairs. We'll count each title's checkouts, using the title as the key. `{}` is an empty dictionary.
- `counts.get(title, 0)` means: the count for this title, or 0 if the title isn't a key yet. Add 1 and store it back.
- Three checkouts, and an empty dictionary to count them in.
- 'Dune' isn't a key yet, so `.get()` gives 0. 0 + 1 = 1, stored under 'Dune'.
- 'Beloved' is new too, so it gets its own key with a count of 1.
- 'Dune' again. Now it is a key, so `.get()` returns 1, and 1 + 1 = 2.
- Each title appears once, with its total.

**Missing keys**

- What about a title nobody borrowed? Square brackets require the key to exist.
- KeyError: there's no 'Neuromancer' key, so Python stops.
- When a key might be missing, use `.get()` with a default. Neuromancer has 0 checkouts, and nothing crashes.

**Key idea:** Dictionaries look things up by key, not by position. `counts.get(key, 0)` safely reads a key that may not exist yet. `counts[key]` raises a KeyError when it doesn't.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Create and use dictionaries with key-value pairs
- Access, add, modify, and delete dictionary items
- Use dictionary methods effectively
- Iterate through dictionaries
- Nest dictionaries and combine with lists
- Choose appropriate data structures for problems
- Apply dictionaries to real-world scenarios

## Temas

1. **Dictionary Basics**
   - Creating dictionaries
   - Key-value pairs concept
   - Accessing values by key
   - Dictionary mutability

2. **Dictionary Methods**
   - `.get()`, `.keys()`, `.values()`, `.items()`
   - `.update()`, `.pop()`, `.clear()`
   - `.setdefault()`, `dict.fromkeys()`

3. **Working with Dictionaries**
   - Adding and modifying items
   - Deleting items
   - Checking membership with `in`
   - Iterating through keys, values, items

4. **Advanced Techniques**
   - Nested dictionaries
   - Dictionary comprehensions
   - Combining dictionaries with lists
   - Default values and error handling

5. **Practical Applications**
   - Contact management
   - Data lookup tables
   - Configuration settings
   - Counting and categorizing

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Exercise 5** - Dictionary Delve (assigned this week)
- **Assignment 1** - Due this week (Data Processing with Lists and Tuples)
- **Group Project Idea** - Due this week
- **MIDTERM EXAM** - Covers Weeks 1-6
- **Weekly Discussion** - Participate in forum

## Lecturas

**Required:**
- Mastrodomenico, R. (2022) - Chapter 9 
   - Parker, J. R. (2021) - Chapter 8 
   - Speight, A. (2020) - Chapter 8 

**Recommended:**
- [W3Schools - Python Dictionaries - W3Schools](https://www.w3schools.com/python/python_dictionaries.asp)
- [Real Python - Dictionaries](https://realpython.com/python-dicts/)

## Conceptos clave

```{important}
**Dictionaries use keys instead of indices.** Unlike lists where you access items by position (0, 1, 2...), dictionaries let you access items by meaningful keys ("name", "age", "email").
```

### Why Dictionaries Matter

Dictionaries are everywhere in real programming:
- **JSON data** from web APIs uses dictionary structure
- **Database records** map naturally to dictionaries
- **Configuration files** store settings as key-value pairs
- **Fast lookups** - finding data by key is very efficient
- **Readable code** - `person["name"]` is clearer than `person[0]`

## Dictionaries vs Lists vs Tuples

**Lists:** Ordered, indexed by position, mutable  
**Tuples:** Ordered, indexed by position, immutable  
**Dictionaries:** Unordered*, indexed by key, mutable  

*Note: As of Python 3.7+, dictionaries maintain insertion order

## ¿Qué cambia esta semana?

**Weeks 1-6** focused on sequential data (lists, tuples).  
**Week 7** introduces **associative data** - connecting related information.

Instead of:
```python
student = ["Alice", 20, "Computer Science", 3.8]  # What does each mean?
```

Use:
```python
student = {
    "name": "Alice",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.8
}  # Self-documenting!
```

## Consejos para tener éxito

1. **Think key-value** - Every piece of data needs a descriptive key
2. **Keys must be unique** - Duplicate keys overwrite previous values
3. **Keys must be immutable** - Use strings, numbers, or tuples as keys
4. **Use .get()** - Safer than bracket notation for missing keys
5. **Practice with real data** - Create dictionaries for contacts, inventory, etc.

## Errores comunes que debes evitar

```{warning}
**Watch out for:**
- Using lists as dictionary keys (they're mutable - won't work!)
- Forgetting quotes around string keys
- Trying to access missing keys without .get()
- Modifying a dictionary while iterating over it
- Confusing dictionaries `{}` with sets `{1, 2, 3}`
```

## Midterm Exam Preparation

The midterm covers Weeks 1-6:
- Variables and data types
- Operators and expressions
- String manipulation
- Conditionals (if/elif/else)
- Functions
- Loops (for and while)
- Lists and tuples

**Study Tips:**
- Review all exercises from Weeks 1-6
- Practice writing functions
- Work through loop problems
- Understand list methods
- Be able to debug code

---

Let's start with [Dictionary Basics](dictionaries-basics.md)!

## 🤖 Primero los fundamentos: la IA y esta semana

AI merges and updates dictionaries in one line. Knowing that keys are unique is how you notice when data is silently overwritten. This week's chapters end with an **AI check**.


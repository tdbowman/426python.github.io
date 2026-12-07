# Week 2: Syntax & Variables

## Descripción general

Welcome to Week 2! This week builds on what you learned in Week 1 by diving deeper into Python syntax and exploring the different data types available in Python. You'll learn how Python interprets your code and how to work with numbers, text, and logical values.

## Watch: Variables & Data Types

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week02.html
:width: 100%
:label: week02-animation

**Week 2 animation (1:14).** Names, values, and the kinds of data Python can store. Watch the code on the left, and what Python stores and prints on the right. Pause anytime.
:::

:::{dropdown} Versión en texto de la animación
**Write it**

- Four facts about one book in our catalog, each stored in a variable. The name goes on the left, the value on the right.

**Ejecútalo**

- Line 1 assigns "Dune" to title. Text in quotes is a string, type str.
- A whole number with no decimal point is an int.
- A number with a decimal point is a float.
- True and False are booleans, type bool. They must be capitalized.

**Is assigned**

- Someone checks out our only copy. As math, copies = copies - 1 is impossible. In Python, = means “is assigned.”
- Python works out the right side first: copies - 1 is 1 - 1, which is 0. Then it stores 0 in copies, replacing the old value.
- A comparison like copies > 0 produces a bool. We use it to update on_shelf.
- 0 > 0 is False, so on_shelf now holds False.
- `print()` looks up each name and shows its current value.

**Case matters**

- Now one small change: a capital T in Title.
- Python is case-sensitive. Title and title are different names, and only title exists in memory.

**Key idea:** A variable is a name for a value. Read = as “is assigned.” Every value has a type (str, int, float, bool). Python works out the right side first, then stores the result under the name on the left.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Understand Python's indentation rules and why they matter
- Identify and use the four basic data types: integers, floats, strings, and booleans
- Check the type of any variable using the `type()` function
- Perform mathematical operations with proper order of operations
- Use comparison operators to make decisions
- Concatenate strings and convert between data types
- Write conditional statements using if/elif/else
- Debug common syntax and type errors

## Temas

1. **Python Syntax Fundamentals**
   - Indentation rules
   - Code blocks
   - Common syntax errors and how to fix them

2. **Data Types**
   - Integers (int)
   - Floating-point numbers (float)
   - Strings (str)
   - Booleans (bool)
   - Type checking and conversion

3. **Mathematical Operations**
   - Basic arithmetic operators (+, -, *, /)
   - Order of operations (PEMDAS)
   - Working with mixed data types

4. **String Manipulation**
   - String concatenation
   - Combining strings with other types
   - Common string errors

5. **Conditional Logic**
   - if/elif/else statements
   - Comparison operators (==, !=, >, <, >=, <=)
   - Logical flow control

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Exercise 2** - Variable data types and operations (assigned this week)
- **Intro Video** - Due this week (from Week 1)
- **Exercise 1** - Due this week (from Week 1)
- **Weekly Discussion** - Participate in the discussion forum

## Lecturas

**Required:**
- Speight, A. (2020) - Chapters 5-7
   - Parker, J. R. (2021) - Chapter 1
  
**Supplemental:**
- [Python Data Types - W3Schools](https://www.w3schools.com/python/python_datatypes.asp)
- [Python Operators - Real Python](https://realpython.com/python-operators-expressions/)
- [A Quick Tour of Python Language Syntax](https://jakevdp.github.io/WhirlwindTourOfPython/02-basic-python-syntax.html)

## Conceptos clave

```{important}
**Python is a dynamically-typed language** - This means you don't have to declare what type of data a variable holds. Python figures it out automatically! This is different from languages like Java or C++.
```

### Why Data Types Matter

When you design applications, you often expect certain types of data from users or other sources (databases, files, etc.). Understanding data types helps you:

- Prevent errors in your programs
- Perform the right operations on your data
- Convert data between formats when needed
- Debug issues more effectively

## ¿Qué cambia esta semana?

Week 1 introduced you to variables and basic naming. This week you'll learn:

- **HOW** Python interprets your code (syntax rules)
- **WHAT** kinds of data you can store (data types)
- **WHY** mixing data types can cause errors
- **WHEN** to convert between types

## Consejos para tener éxito

1. **Practice with the interactive notebooks** - Run every code example yourself
2. **Experiment with errors** - Try breaking the code to understand error messages
3. **Use type()** frequently - Check what type your variables are
4. **Comment your code** - Explain what each section does
5. **Ask questions** - If you're confused, post in the discussion forum!

## Errores comunes que debes evitar

```{warning}
**Watch out for these common errors:**
- Forgetting to indent code blocks
- Mixing up `=` (assignment) with `==` (comparison)
- Trying to concatenate strings with numbers directly
- Case sensitivity: `myVar` ≠ `myvar` ≠ `MyVar`
```

## 🤖 Primero los fundamentos: la IA y esta semana

AI rarely makes syntax errors, but it makes logic errors. Reading error messages and understanding types and operators is how you catch them. This week's chapters end with an **AI check**.

## ¿Qué sigue?

After completing Week 2, you'll be ready for Week 3 where we'll explore:
- More advanced variable operations
- User input and output
- String methods and formatting
- Working with multiple variables

---

Let's get started with [Python Syntax](syntax.md)!

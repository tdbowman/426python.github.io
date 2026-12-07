# Week 6: Lists & Tuples

## Overview

Welcome to Week 6! Lists and tuples are fundamental data structures in Python. They let you store collections of data and work with them efficiently.

## Watch: Lists & Tuples

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/week06.html
:width: 100%
:label: week06-animation

**Week 6 animation (1:16).** Collections you can change, and collections you can't. Watch the code on the left, and what Python stores and prints on the right. Pause anytime.
:::

:::{dropdown} Text version of the animation
**Lists change**

- A list holds items in order, inside square brackets.
- titles now refers to a list of two strings.
- Lists are mutable: you can change them after they're made. `.append()` adds an item to the end.
- Same list, now with three items.

**Sort it**

- Let's sort the titles and keep the result in ranked.
- titles is now sorted, but ranked is None! `.sort()` changes the list in place and returns None.
- It's the same trap as print vs. return in Week 4: no return value means None.
- `sorted()` is different: it leaves the original alone and returns a new, sorted list.
- Now ranked holds the sorted copy, and titles keeps its original order.

**Tuples don't**

- A tuple uses parentheses. Tuples are immutable: once made, they can't change. Good for a fixed record, like a branch's name and ZIP code.
- Reading works just like a list. Indexes start at 0, so `branch[0]` is the first item.
- But what if we try to change an item?
- Python refuses. That's the point of a tuple: the record stays exactly as it was made.

**Key idea:** Lists are mutable. Tuples are immutable. Change a list in place with methods like `.append()` and `.sort()`, which return None. Use `sorted()` for a new list, and a tuple for a record that shouldn't change.
:::

## Learning Objectives

By the end of this week, you will be able to:

- Create and manipulate lists
- Use list methods (append, insert, remove, pop, etc.)
- Slice lists to extract portions
- Sort and reverse lists
- Understand when lists are mutable
- Create and use tuples
- Understand when to use tuples vs lists
- Combine lists/tuples with loops
- Use list comprehensions (introduction)

## Topics Covered

1. **Lists Fundamentals**
   - Creating lists
   - Accessing elements (indexing)
   - Slicing lists
   - List mutability

2. **List Methods**
   - Adding: `append()`, `insert()`, `extend()`
   - Removing: `remove()`, `pop()`, `clear()`
   - Organizing: `sort()`, `reverse()`
   - Finding: `index()`, `count()`

3. **Working with Lists**
   - Looping through lists
   - List comprehensions
   - Nested lists
   - Copying lists (shallow vs deep)

4. **Tuples**
   - Creating tuples
   - Tuple immutability
   - Tuple unpacking
   - When to use tuples vs lists

5. **Practical Applications**
   - Storing related data
   - Processing collections
   - Managing ordered data
   - Returning multiple values from functions

## Assignments This Week

```{note}
All assignments are due by 11:59 PM on the specified date in Canvas
```

- **Exercise 4** - Due Monday (from Week 5)
- **Assignment 1** - Due Friday of this week (Data Processing with Functions)
- **Weekly Discussion** - Participate in forum

## Readings

**Required:**
- Mastrodomenico, R. (2022) - Chapters 7 & 8
   - Parker -Chapter 3
   - Speight - Chapter 8
   - Review course materials

**Recommended:**
- [W3Schools - Python Lists](https://www.w3schools.com/python/python_lists.asp)
- [W3Schools - Python Tuples](https://www.w3schools.com/python/python_tuples.asp)
- [Real Python - Lists and Tuples](https://realpython.com/python-lists-tuples/)

## Key Concepts

```{important}
**Lists are mutable** (can be changed).  
**Tuples are immutable** (cannot be changed).  

Use lists when you need to modify data.  
Use tuples when data shouldn't change.
```

### Lists vs Tuples

**Lists:**
- Mutable - can add, remove, change items
- Square brackets: `[1, 2, 3]`
- More memory, slightly slower
- Use for collections that change

**Tuples:**
- Immutable - cannot change after creation
- Parentheses: `(1, 2, 3)`
- Less memory, slightly faster
- Use for fixed data, function returns, dictionary keys

## What You'll Build

This week you'll create programs that:
- Manage shopping lists
- Process student grades
- Organize data collections
- Track inventory
- Analyze sequences

## Tips for Success

1. **Practice indexing** - Remember it starts at 0!
2. **Try methods** - Experiment with each list method
3. **Use loops** - Lists and loops work great together
4. **Understand mutability** - Know when changes affect original
5. **Choose wisely** - Pick lists or tuples based on needs

---

Let's start with [Lists Fundamentals](lists-basics.md)!

## 🤖 Foundations First: AI and This Week

AI list code usually works. Knowing the difference between a copy and a second name for a list is how you catch the times it doesn't. This week's chapters end with an **AI check**.


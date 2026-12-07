# Working with Files in Python

## Opening and Reading Files

```{tip}
**Run the examples yourself.** The examples on this page read a few small files. Run this once (in a notebook, in Colab, or in a `.py` file) to create them in your current folder, then every example below works as written.
```

```python
# Create the sample files used on this page
import csv

with open("data.txt", "w") as f:
    f.write("First line of data\nSecond line of data\nThird line of data\n")

with open("story.txt", "w") as f:
    f.write("Once upon a time, a student opened a file.\nThe file was read, and the student was happy.\n")

with open("document.txt", "w") as f:
    f.write("Python makes working with files simple and readable.\n")

with open("server.log", "w") as f:
    f.write("INFO Server started\nERROR Disk almost full\nINFO User logged in\nERROR Connection lost\n")

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Name", "Age"], ["Alice", 20], ["Bob", 21], ["Chen", 19]])

with open("grades.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Name", "Score"], ["Alice", 92], ["Bob", 85], ["Chen", 78]])

print("Sample files created: data.txt, story.txt, document.txt, server.log, students.csv, grades.csv")
```


### The Basic Way (Not Recommended)

```python
# Open file
file = open("data.txt", "r")

# Read content
content = file.read()
print(content)

# MUST close file!
file.close()
```

### The Better Way - with Statement

```python
# File automatically closes when done
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# File is already closed here!
```

```{important}
**Always use `with open()` for file operations!**  
It automatically closes files even if errors occur.
```

## File Modes

| Mode | Meaning | Creates if Missing? |
|------|---------|---------------------|
| `'r'` | Read (default) | No - Error if missing |
| `'w'` | Write (overwrites!) | Yes |
| `'a'` | Append | Yes |
| `'r+'` | Read and write | No |
| `'w+'` | Write and read | Yes |
| `'b'` | Binary mode | Use with others: 'rb', 'wb' |

## Reading Files

### read() - Entire File as String

```python
with open("story.txt", "r") as file:
    content = file.read()
    print(content)
    print(type(content))  # str
```

### readline() - One Line at a Time

```python
with open("data.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print(line1)  # First line
    print(line2)  # Second line
```

### readlines() - All Lines as List

```python
with open("data.txt", "r") as file:
    lines = file.readlines()
    print(type(lines))  # list
    for line in lines:
        print(line.strip())  # Remove \n
```

### Best Way - Iterate Directly

```python
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())
```

## Writing Files

### Write to File

```python
# Write (overwrites file!)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is line 2.\n")
```

### Append to File

```python
# Append (adds to end)
with open("log.txt", "a") as file:
    file.write("New log entry\n")
```

### Write Multiple Lines

```python
lines = [
    "First line\n",
    "Second line\n",
    "Third line\n"
]

with open("output.txt", "w") as file:
    file.writelines(lines)
```

## CSV Files

### Reading CSV

```python
import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)
    
    # Skip header
    header = next(reader)
    
    # Process rows
    for row in reader:
        print(row)  # row is a list
```

### Writing CSV

```python
import csv

students = [
    ["Name", "Age", "Grade"],
    ["Alice", "20", "A"],
    ["Bob", "21", "B"]
]

with open("output.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerows(students)
```

### CSV with Dictionaries

```python
import csv

# Reading
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Name"], row["Age"])

# Writing
students = [
    {"Name": "Alice", "Age": 20},
    {"Name": "Bob", "Age": 21}
]

with open("output.csv", "w", newline='') as file:
    fieldnames = ["Name", "Age"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)
```

## Error Handling

```python
try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("Permission denied!")
```

## Ejemplos prácticos

### Example 1: Word Counter

```python
with open("document.txt", "r") as file:
    text = file.read()
    words = text.split()
    print(f"Word count: {len(words)}")
```

### Example 2: Log Analyzer

```python
error_count = 0
with open("server.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            error_count += 1
            print(line.strip())

print(f"\nTotal errors: {error_count}")
```

### Example 3: Grade Report

```python
# Read grades
grades = {}
with open("grades.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)  # Skip header
    for name, score in reader:
        grades[name] = int(score)

# Calcula las estadísticas
average = sum(grades.values()) / len(grades)

# Write report
with open("report.txt", "w") as file:
    file.write("Grade Report\n")
    file.write("=" * 40 + "\n\n")
    for name, score in grades.items():
        file.write(f"{name}: {score}\n")
    file.write(f"\nAverage: {average:.1f}\n")
```

```{admonition} Comprobación de IA
:class: tip
**What AI tools do here.** AI writes file-handling code that runs, often with mode `"w"` where `"a"` was needed, and without thinking about text encoding.

**What you need to know to check them.** File modes (`"r"`, `"w"`, `"a"`), paths, `with`, and `encoding="utf-8"` for names with accents.

**Try it.** Ask an AI for code that logs each checkout to a file. Run it twice. Is the first checkout still in the file? (Not for graded work; see the course's AI Use Policy.)
```

## Resumen

✅ **with open()** - Always use for automatic file closing  
✅ **Modes** - 'r' read, 'w' write (overwrite), 'a' append  
✅ **Reading** - read(), readline(), readlines(), or iterate  
✅ **Writing** - write(), writelines()  
✅ **CSV module** - Easy CSV file handling  
✅ **Error handling** - Use try/except for file operations  

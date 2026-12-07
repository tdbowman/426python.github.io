# Fundamentos de la robótica (¡sin hardware!)

## ¿Qué es la robótica?

En esencia, la robótica consiste en crear sistemas capaces de:
1. **Percibir** el entorno
2. **Decidir** qué hacer
3. **Actuar** según sus decisiones

**¡No necesitas motores ni circuitos para aprender estos conceptos!**

```python
# Esto SÍ es robótica:
while True:
    # PERCIBIR
    distance = robot.sense_forward()
    
    # DECIDIR
    if distance < 2:
        action = "turn_right"
    else:
        action = "move_forward"
    
    # ACTUAR
    robot.execute(action)
```

---

## Construir un mundo de cuadrícula

Creemos un mundo 2D sencillo donde pueda vivir nuestro robot.

### La clase GridWorld

```python
class GridWorld:
    """A 2D grid environment for robots"""
    
    def __init__(self, width=10, height=10):
        self.width = width
        self.height = height
        self.obstacles = set()  # Conjunto de tuplas (x, y)
        self.goal = None
    
    def add_obstacle(self, x, y):
        """Place an obstacle at position"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.obstacles.add((x, y))
    
    def set_goal(self, x, y):
        """Set the goal position"""
        self.goal = (x, y)
    
    def is_obstacle(self, x, y):
        """Check if position has obstacle"""
        return (x, y) in self.obstacles
    
    def is_valid(self, x, y):
        """Check if position is within bounds and not blocked"""
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False
        return not self.is_obstacle(x, y)
    
    def display(self, robot_pos=None):
        """Print a text representation of the world"""
        for y in range(self.height):
            row = ""
            for x in range(self.width):
                if robot_pos and (x, y) == robot_pos:
                    row += "R "  # Robot
                elif self.goal and (x, y) == self.goal:
                    row += "G "  # Meta
                elif (x, y) in self.obstacles:
                    row += "X "  # Obstáculo
                else:
                    row += ". "  # Vacío
            print(row)
        print()

# Crea un mundo
world = GridWorld(8, 8)
world.add_obstacle(3, 3)
world.add_obstacle(3, 4)
world.add_obstacle(3, 5)
world.set_goal(7, 7)
world.display()
```

**Salida:**
```
. . . . . . . . 
. . . . . . . . 
. . . . . . . . 
. . . X . . . . 
. . . X . . . . 
. . . X . . . . 
. . . . . . . . 
. . . . . . . G 
```

---

## Crear una clase Robot

```python
class Robot:
    """A simple robot that can move in a grid world"""
    
    # Constantes de dirección
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3
    
    def __init__(self, world, x=0, y=0):
        self.world = world
        self.x = x
        self.y = y
        self.direction = self.NORTH
        self.step_count = 0
        self.log = []
    
    def get_position(self):
        """Return current position"""
        return (self.x, self.y)
    
    def get_direction_name(self):
        """Get direction as string"""
        directions = ["NORTH", "EAST", "SOUTH", "WEST"]
        return directions[self.direction]
    
    def turn_left(self):
        """Turn 90 degrees left"""
        self.direction = (self.direction - 1) % 4
        self.log.append(f"Step {self.step_count}: Turned left to {self.get_direction_name()}")
    
    def turn_right(self):
        """Turn 90 degrees right"""
        self.direction = (self.direction + 1) % 4
        self.log.append(f"Step {self.step_count}: Turned right to {self.get_direction_name()}")
    
    def get_forward_position(self):
        """Calculate position one step forward"""
        x, y = self.x, self.y
        
        if self.direction == self.NORTH:
            y -= 1
        elif self.direction == self.EAST:
            x += 1
        elif self.direction == self.SOUTH:
            y += 1
        elif self.direction == self.WEST:
            x -= 1
        
        return (x, y)
    
    def can_move_forward(self):
        """Check if robot can move forward"""
        next_x, next_y = self.get_forward_position()
        return self.world.is_valid(next_x, next_y)
    
    def move_forward(self):
        """Move forward one step if possible"""
        if self.can_move_forward():
            self.x, self.y = self.get_forward_position()
            self.step_count += 1
            self.log.append(f"Step {self.step_count}: Moved to ({self.x}, {self.y})")
            return True
        else:
            self.log.append(f"Step {self.step_count}: Cannot move forward - blocked!")
            return False
    
    def at_goal(self):
        """Check if robot reached the goal"""
        return (self.x, self.y) == self.world.goal
    
    def sense_forward(self):
        """Return distance to obstacle ahead (simple sensor)"""
        distance = 0
        x, y = self.x, self.y
        
        # Avanza en la dirección actual hasta chocar con un obstáculo o con el borde
        while True:
            if self.direction == self.NORTH:
                y -= 1
            elif self.direction == self.EAST:
                x += 1
            elif self.direction == self.SOUTH:
                y += 1
            elif self.direction == self.WEST:
                x -= 1
            
            distance += 1
            
            # Comprueba si chocó con un obstáculo o con el límite
            if not self.world.is_valid(x, y):
                return distance
            
            # Evita un bucle infinito
            if distance > max(self.world.width, self.world.height):
                return distance
    
    def print_log(self):
        """Print all logged actions"""
        for entry in self.log:
            print(entry)
```

---

## Usar el robot

### Ejemplo 1: control manual

```python
# Crea el mundo y el robot
world = GridWorld(8, 8)
world.add_obstacle(3, 3)
world.set_goal(5, 0)

robot = Robot(world, x=0, y=0)

# Comandos manuales
print("Initial state:")
world.display(robot.get_position())

robot.move_forward()  # No puede avanzar (se sale de la cuadrícula)
robot.turn_right()
robot.move_forward()
robot.move_forward()
robot.turn_left()
robot.move_forward()

print("\nAfter movements:")
world.display(robot.get_position())

print("\nRobot log:")
robot.print_log()
```

### Ejemplo 2: un comportamiento autónomo sencillo

```python
def simple_navigator(robot, max_steps=50):
    """Navigate to goal using simple right-hand rule"""
    
    step = 0
    while not robot.at_goal() and step < max_steps:
        if robot.can_move_forward():
            robot.move_forward()
        else:
            robot.turn_right()
        
        step += 1
        
        # Muestra el progreso cada 10 pasos
        if step % 10 == 0:
            print(f"\nStep {step}:")
            robot.world.display(robot.get_position())
    
    if robot.at_goal():
        print(f"\n🎉 Goal reached in {robot.step_count} steps!")
    else:
        print(f"\n❌ Goal not reached after {max_steps} steps")
    
    return robot.at_goal()

# Úsalo
world = GridWorld(8, 8)
world.set_goal(7, 7)
robot = Robot(world, x=0, y=0)

simple_navigator(robot)
```

---

## Sensores: detección virtual

### Sensor de distancia

```python
# ¿Qué tan lejos está el obstáculo?
distance = robot.sense_forward()
print(f"Distance ahead: {distance}")

# Úsalo para decidir
if distance < 2:
    print("Obstacle very close - turning!")
    robot.turn_right()
elif distance < 5:
    print("Obstacle ahead - preparing to turn")
```

### Detección de obstáculos (booleana)

```python
def has_obstacle_ahead(robot):
    """Simple yes/no obstacle detection"""
    return not robot.can_move_forward()

# Úsalo
if has_obstacle_ahead(robot):
    robot.turn_left()
else:
    robot.move_forward()
```

### Detección de la meta

```python
def distance_to_goal(robot):
    """Manhattan distance to goal"""
    if not robot.world.goal:
        return None
    
    gx, gy = robot.world.goal
    return abs(robot.x - gx) + abs(robot.y - gy)

# Úsalo
dist = distance_to_goal(robot)
print(f"Distance to goal: {dist}")
```

---

## El bucle de percibir, pensar y actuar

Este es el corazón de la robótica:

```python
def autonomous_robot(robot, max_steps=100):
    """Demonstrate sense-think-act loop"""
    
    for step in range(max_steps):
        # PERCIBIR
        can_move = robot.can_move_forward()
        dist_to_goal = distance_to_goal(robot)
        
        # PENSAR (decidir según los sensores)
        if robot.at_goal():
            action = "celebrate"
        elif can_move and dist_to_goal > 5:
            action = "move_forward"
        elif can_move:
            action = "move_carefully"
        else:
            action = "turn_and_search"
        
        # ACTUAR (ejecutar la decisión)
        if action == "celebrate":
            print(f"🎉 Goal reached in {step} steps!")
            break
        elif action == "move_forward":
            robot.move_forward()
        elif action == "move_carefully":
            robot.move_forward()
            # Revisa los alrededores con más cuidado
        elif action == "turn_and_search":
            robot.turn_right()
        
        # Muestra el estado cada pocos pasos
        if step % 20 == 0:
            print(f"\nStep {step}:")
            robot.world.display(robot.get_position())
```

---

## Ejemplo práctico: un robot de biblioteca

```python
class LibraryRobot(Robot):
    """A robot that finds books in a library"""
    
    def __init__(self, world, x=0, y=0):
        super().__init__(world, x, y)
        self.books_found = []
    
    def find_book(self, book_location):
        """Navigate to a book location"""
        self.world.set_goal(*book_location)
        print(f"Searching for book at {book_location}")
        
        # Navegación sencilla
        while not self.at_goal():
            if self.can_move_forward():
                self.move_forward()
            else:
                self.turn_right()
            
            if self.step_count > 100:
                print("Book not found - path blocked")
                return False
        
        self.books_found.append(book_location)
        print(f"✓ Book found! Total books: {len(self.books_found)}")
        return True

# Usa el robot de biblioteca
library = GridWorld(15, 15)
# Agrega estanterías como obstáculos
for x in range(3, 12):
    library.add_obstacle(x, 5)
    library.add_obstacle(x, 10)

lib_robot = LibraryRobot(library, x=0, y=0)
lib_robot.find_book((14, 14))
library.display(lib_robot.get_position())
```

---

```{admonition} Comprobación de IA
:class: tip
**Qué hacen aquí las herramientas de IA.** La IA escribe código para controlar robots, incluidos los bucles de percibir, pensar y actuar.

**Lo que necesitas saber para revisarlas.** Qué debe hacer el robot cuando la lectura de un sensor falta o es incorrecta, y que todo bucle necesita una forma segura de detenerse. En la robótica, un error mueve algo en el mundo real.

**Pruébalo.** Pídele a una IA un bucle de percibir, pensar y actuar para el robot de biblioteca. ¿Qué hace su código si el sensor de distancia devuelve `None`? (No es para trabajos calificados; consulta la política de uso de IA del curso.)
```

## Resumen

✅ **Robótica = percibir + decidir + actuar**  
✅ **La simulación enseña conceptos reales**  
✅ **La POO es perfecta para diseñar robots**  
✅ **Los mundos de cuadrícula permiten navegar**  
✅ **Los sensores virtuales aportan datos**  
✅ **Los algoritmos de decisión controlan el comportamiento**  

---

**Siguiente:** ¡construye robots más complejos en tu proyecto final!

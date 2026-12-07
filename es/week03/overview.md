# Semana 3: Variables y tipos de datos (avanzado)

## Descripción general

¡Te damos la bienvenida a la semana 3! Esta semana profundizamos en el trabajo con cadenas, aprendemos a obtener datos del usuario y dominamos las conversiones de tipos. Te apoyarás en la base de las semanas 1-2 para crear programas más interactivos.

## Mira: la entrada siempre es una cadena

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/es-week03.html
:width: 100%
:label: week03-animation

**Animación de la semana 3 (1:02).** Obtener datos del usuario y convertirlos antes de hacer cuentas. Observa el código a la izquierda y, a la derecha, lo que Python guarda e imprime. Puedes pausar cuando quieras.
:::

:::{dropdown} Versión en texto de la animación
**Pregúntale al usuario**

- `input()` muestra un mensaje, espera a que el usuario escriba y devuelve lo que escribió. Preguntemos cuántos días lleva vencido un libro.
- El usuario escribe 3. Pero mira la memoria: '3' entre comillas, de tipo str. `input()` siempre devuelve texto, aunque escribas un número.

**Haz la cuenta**

- La multa es de 25 centavos por día, así que multiplicamos.
- Python se detiene: '3' es texto, no el número 3. (Texto por un número entero lo repite: `'3' * 2` es '33'. Texto por 0.25 es un error.)

**Conviértelo**

- La solución: envuelve `input()` en `int()`. `int()` convierte el texto '3' en el número entero 3.
- Se escribe lo mismo, pero ahora la memoria guarda 3 sin comillas: un int.
- Ahora la cuenta funciona: 3 * 0.25 es 0.75.

**Muestra el resultado**

- Una f-string empieza con una f antes de las comillas. Cada `{name}` dentro de ella se rellena con el valor de esa variable.
- `{fee}` se convierte en 0.75, y el usuario ve su multa por retraso.

**Idea clave:** todo lo que te da `input()` es una cadena. Aunque el usuario escriba un número, recibes texto. Conviértelo con `int()` o `float()` antes de hacer cuentas con él.
:::

## Objetivos de aprendizaje

Al terminar esta semana, podrás:

- Usar métodos de cadenas avanzados para manipular texto
- Obtener la entrada del usuario con la función `input()`
- Validar y convertir la entrada del usuario
- Dar formato a las cadenas de varias maneras
- Trabajar con caracteres de escape
- Rebanar y manipular cadenas de forma eficiente
- Combinar varios conceptos para resolver problemas

## Temas

1. **Métodos de cadenas**
   - `.upper()`, `.lower()`, `.title()`, `.capitalize()`
   - `.strip()`, `.lstrip()`, `.rstrip()`
   - `.replace()`, `.find()`, `.count()`
   - `.split()` y `.join()`
   - `.startswith()` y `.endswith()`

2. **Entrada del usuario**
   - Usar `input()` para obtener datos de los usuarios
   - Entender que toda entrada es una cadena
   - Convertir la entrada a otros tipos de datos
   - Validar la entrada del usuario
   - Manejar los errores de entrada comunes

3. **Formato de cadenas**
   - F-strings (literales de cadena con formato)
   - El método `.format()`
   - Repaso de la concatenación de cadenas
   - Formato de números (decimales, porcentajes)

4. **Caracteres de escape**
   - Salto de línea `\n`
   - Tabulación `\t`
   - Barra invertida `\\`
   - Comillas dentro de las cadenas

5. **Rebanado de cadenas**
   - Acceder a caracteres individuales
   - Rebanar subcadenas
   - Índices negativos
   - Valores de paso en el rebanado

## Tareas de esta semana

```{note}
Todas las tareas se entregan en Canvas antes de las 11:59 p. m. de la fecha indicada
```

- **Ejercicio 3**: cadenas y formato (se asigna esta semana y se entrega en la semana 5)
- **Ejercicio 2**: se entrega esta semana (de la semana 2)
- **Discusión semanal**: participa en el foro

## Lecturas

**Obligatoria:**
- Mastrodomenico, R. (2022): capítulo 12

**Recomendadas (en inglés):**
- [Python String Methods](https://www.w3schools.com/python/python_ref_string.asp)
- [Python Input Function](https://www.geeksforgeeks.org/taking-input-in-python/)
- [F-Strings Guide](https://realpython.com/python-f-strings/)

## Conceptos clave

```{important}
**¡Toda la entrada de los usuarios es una CADENA!** Aunque alguien escriba "42", Python lo recibe como la cadena "42", no como el entero 42. Si necesitas un número, tienes que convertirla.
```

### Por qué importa manipular cadenas

En la programación del mundo real:
- La entrada del usuario necesita limpieza (quitar espacios, corregir mayúsculas)
- Los datos de archivos o bases de datos a menudo necesitan formato
- Construir mensajes e informes requiere manipular cadenas
- La validación garantiza la calidad de los datos

## ¿Qué cambia esta semana?

La **semana 2** presentó los tipos de datos y las operaciones básicas.  
La **semana 3** se centra en:
- **Programas interactivos**: obtener datos de los usuarios
- **El poder de las cadenas**: manipular texto con eficacia
- **Validación real**: comprobar que la entrada tenga sentido
- **Formato profesional**: hacer que la salida se vea bien

## Consejos para tener éxito

1. **Practica con `input()`**: haz que todos tus programas sean interactivos
2. **Experimenta con los métodos de cadenas**: prueba a encadenar varios métodos
3. **Valida siempre la entrada**: revisa tipos y valores
4. **Usa f-strings**: son la forma moderna y limpia de dar formato
5. **Prueba los casos límite**: ¿y si el usuario no escribe nada? ¿O escribe el tipo equivocado?

## Errores comunes que debes evitar

```{warning}
**Cuidado con:**
- Olvidar convertir a número lo que devuelve `input()`
- No manejar las cadenas vacías que escribe el usuario
- Confundir las posiciones de los índices de una cadena (recuerda: ¡empiezan en 0!)
- Olvidar que las cadenas son inmutables (no se pueden cambiar en su lugar)
- No validar la entrada del usuario antes de usarla
```

## Aplicaciones en el mundo real

Los conceptos de esta semana hacen funcionar:
- **Formularios web**: validan el registro de usuarios
- **Limpieza de datos**: preparan datos desordenados para el análisis
- **Chatbots**: procesan los mensajes de los usuarios
- **Informes**: dan un formato profesional a la salida
- **Procesamiento de archivos**: leen y limpian archivos de texto

## 🤖 Primero los fundamentos: la IA y esta semana

La IA limpia texto con una cadena de métodos. Saber qué le hace cada método a los nombres reales es la forma de detectar lo que rompe. Los capítulos de esta semana terminan con una **comprobación de IA**.

## ¿Qué sigue?

Después de la semana 3 pasarás a la semana 4, donde aprenderás sobre las **funciones**: cómo organizar el código en bloques reutilizables que hacen los programas más potentes y fáciles de mantener.

---

¡Empecemos con los [Métodos de cadenas](string-methods.md)!

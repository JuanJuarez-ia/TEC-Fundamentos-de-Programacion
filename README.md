# 🎵 Music Habits Age Predictor

Es un programa en python que analiza los hábitos musicales de una persona, le muestra su perfil musical y estima su edad usando una **regresion lineal simple** calculada a partir de una base de datos de 7,500 usuarios de plataformas de streaming (`database.csv`).

## Contexto

Hoy casi todas las personas escuchan musica todos los días: en el transporte, mientras trabajan, mientras estudian o para relajarse. Plataformas como Spotify o Apple Music guardan muchísima informacion sobre lo que escuchamos y la usan para hacer resumenes como el "Spotify Wrapped" y recomendaciones.

Este proyecto busca hacer algo parecido pero desde la consola: el usuario responde un cuestionario sobre cuántas horas escucha música, en qué momentos la escucha y qué tan seguido escucha 16 géneros distintos. Con esas respuestas el programa calcula datos curiosos, encuentra su perfil musical, estima su edad comparándolo con miles de personas y le muestra recomendaciones que dejaron otros usuarios.

## ¿Por que se hizo este proyecto?

Para aplicar en un solo programa todo lo visto en el curso de Fundamentos de Programación: operadores, condicionales, ciclos, listas, matrices, cadenas, archivos y funciones. Ademas porque la música es algo que le interesa a casi todo el mundo (y mi favorito en especial), así que el programa es facil de probar y entretenido de usar y tambien para entender, de forma muy basica, como funciona un modelo que "aprende" de datos (la regresión lineal), programandolo a mano y sin librerías externas.

## ¿Para que sirve?

1. Le da al usuario un resumen de sus habitos musicales (que parte de su día y de su año pasa escuchando musica).
2. Le dice qué perfil musical tiene segun los generos que mas escucha.
3. Muestra como se puede usar una base de datos real para hacer una estimacion (la edad) con matematicas sencillas.
4. Funciona como una pequeña comunidad: cada usuario deja una recomendación de su género favorito que los siguientes usuarios pueden leer.

## Requisitos

- **Python 3.8 o superior**.
- **No necesita instalar ninguna librería.** Solo se usa el módulo `time`, que ya viene incluido con Python.

## Instalacion y ejecucion

1. Clona este repositorio primero en la linea de comandos:
   ```
   git clone https://github.com/JuanJuarez-ia/TEC-Fundamentos-de-Programacion.git
   ```
2. Entra a la carpeta del proyecto:
   ```
   cd TEC-Fundamentos-de-Programacion
   ```
3. Ejecuta el programa (los archivos `database.csv` y `recomendaciones.txt` ya vienen en el repositorio, en la misma carpeta que `main.py`):
   ```
   python main.py
   ```
   En Mac o Linux puede ser `python3 main.py`.

## Estructura del proyecto

```
── main.py               # Programa principal: preguntas al usuario y ciclo del programa
── analiticas.py         # Calculos: datos curiosos, matriz de perfiles, regresion y recomendaciones
── database.csv          # Base de datos de 5,000 usuarios (edad, genero, minutos al dia, etc.)
── recomendaciones.txt   # Recomendaciones que van dejando los usuarios
── README.md             # Documentacion del proyecto
```

## Base de datos (`database.csv`)

Cada línea es un usuario y las columnas están separadas por comas. El programa usa tres columnas:

| Columna | Uso en el programa |
|---|---|
| `Age` | Es lo que queremos estimar (variable **y**) |
| `Top Genre` | Para usar solo a las personas con el mismo género favorito que el usuario |
| `Minutes Streamed Per Day` | Es el dato con el que se estima la edad (variable **x**) |

El archivo se lee con `open()` y cada línea se separa con `split(",")`, sin usar pandas.

## Regresion lineal simple

La regresión lineal simple busca la recta que mejor se acomoda a los datos:

```
edad = pendiente * minutos_al_dia + intercepto
```

La pendiente y el intercepto se calculan con el método de mínimos cuadrados:

```
pendiente  = suma((x - promedio_x) * (y - promedio_y)) / suma((x - promedio_x)^2)
intercepto = promedio_y - pendiente * promedio_x
```

Donde **x** son los minutos al día de cada persona de la base de datos y **y** su edad. Si el genero favorito del usuario existe en la base de datos la recta se calcula solo con las personas de ese genero; si no existe, se usa a todas las personas. Al final se sustituyen los minutos del usuario (horas × 60) en la recta para obtener su edad estimada.

**Limitacion:** en esta base de datos los minutos al día casi no cambian con la edad, por lo que la estimación siempre queda cerca de la edad promedio (entre 33 y 39 años). El programa sirve para mostrar como funciona el método, no para adivinar la edad con exactitud.

## Algoritmo

1. Preguntar al usuario cuantas horas al dia escucha musica (validando que sea un numero de 0 a 24).
2. Hacer tres preguntas de sí o no y guardar 1 si responde que sí y 0 si responde que no.
3. Preguntar que tan seguido escucha cada uno de los 16 generos (de 1 a 4) y guardar cada respuesta en la lista.
4. Mostrar el menu de generos y pedir el número de su genero favorito (de 1 a 16).
5. Mostrar una cuenta regresiva de 3 segundos.
6. Calcular el porcentaje del día y las horas al año que escucha música y mostrarlos letra por letra.
7. Acomodar las frecuencias de los generos en una matriz de 4 x 4 (una fila por perfil), sumar cada fila y mostrar el perfil con la suma mas alta.
8. Leer `database.csv`, calcular la regresión lineal simple y mostrar la edad estimada.
9. Buscar en `recomendaciones.txt` las recomendaciones de su genero favorito y mostrarlas.
10. Pedir una nueva recomendación y guardarla al final de `recomendaciones.txt`.
11. Preguntar si quiere continuar. Si responde "n" o "no", el programa termina; si no, regresa al paso 1.

## Pseudocódigo

```
INICIO DEL PROGRAMA

  FUNCION pedir_entero(mensaje, minimo, maximo):
      MIENTRAS el numero no sea valido:
          texto = input(mensaje)
          SI texto solo tiene digitos Y esta entre minimo y maximo:
              numero valido
          SINO:
              Imprimir mensaje de error
      RETORNAR numero

  FUNCION pedir_si_no(mensaje):
      MIENTRAS la respuesta no sea valida:
          texto = input(mensaje) en minusculas y sin espacios
          SI texto es "yes", "y", "si" o "s": RETORNAR 1
          SI texto es "no" o "n": RETORNAR 0
          SINO: Imprimir mensaje de error

  FUNCION respuestas_user():
      respuestas = lista vacia
      Agregar pedir_entero("Horas al dia", 0, 24)
      Agregar pedir_si_no("Escucha trabajando?")
      Agregar pedir_si_no("Descubre nueva musica?")
      Agregar pedir_si_no("Escucha otros idiomas?")
      PARA CADA genero EN los 16 generos:
          Agregar pedir_entero("Frecuencia de " + genero, 1, 4)
      Mostrar menu de generos
      fav_genre = pedir_entero("Genero favorito", 1, 16)
      RETORNAR respuestas, fav_genre

  FUNCION informe(respuestas, fav_genre):
      porcentaje = (horas * 100) / 24
      horas_anio = horas * 365
      Imprimir datos curiosos letra por letra

      matriz = 4 filas (perfiles) x 4 columnas (generos)
      PARA CADA fila EN matriz:
          Guardar la suma de la fila
      Imprimir el perfil con la suma mas alta

      Leer database.csv y guardar minutos (x) y edades (y)
      Calcular pendiente e intercepto con minimos cuadrados
      edad = pendiente * (horas * 60) + intercepto
      Imprimir edad estimada

      PARA CADA linea EN recomendaciones.txt:
          SI la linea empieza con el genero favorito:
              Imprimir la recomendacion
      Pedir nueva recomendacion y agregarla al archivo

  acabar = Falso
  MIENTRAS NO acabar:
      respuestas, fav_genre = respuestas_user()
      PARA i DESDE 3 HASTA 1:
          Imprimir "Cargando analiticas en " + i
          Esperar 1 segundo
      informe(respuestas, fav_genre)
      SI el usuario responde "n" o "no":
          acabar = Verdadero

FIN DEL PROGRAMA
```

## Funciones de Python utilizadas

Funciones y métodos de Python que se usan en el programa, qué hacen y su referencia en la documentación oficial:

| Función | ¿Qué hace en el programa? | Referencia |
|---|---|---|
| `input()` | Lee lo que escribe el usuario | [docs](https://docs.python.org/3/library/functions.html#input) |
| `print()` | Muestra texto. Con `end=""` y `flush=True` se imprime letra por letra | [docs](https://docs.python.org/3/library/functions.html#print) |
| `int()` / `float()` | Convierten texto a número entero o decimal | [int](https://docs.python.org/3/library/functions.html#int) · [float](https://docs.python.org/3/library/functions.html#float) |
| `round()` | Redondea el porcentaje y la edad estimada | [docs](https://docs.python.org/3/library/functions.html#round) |
| `range()` | Genera los números de la cuenta regresiva y de los ciclos | [docs](https://docs.python.org/3/library/stdtypes.html#range) |
| `len()` | Cuenta cuántos datos tiene una lista | [docs](https://docs.python.org/3/library/functions.html#len) |
| `sum()` | Suma los valores de una fila de la matriz o de una lista | [docs](https://docs.python.org/3/library/functions.html#sum) |
| `max()` | Encuentra el puntaje más alto de los perfiles | [docs](https://docs.python.org/3/library/functions.html#max) |
| `list.append()` | Agrega una respuesta al final de la lista | [docs](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) |
| `list.index()` | Encuentra la posición del perfil con mayor puntaje | [docs](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) |
| `str.strip()` | Quita espacios y saltos de línea al inicio y al final del texto | [docs](https://docs.python.org/3/library/stdtypes.html#str.strip) |
| `str.lower()` / `str.upper()` | Pasan el texto a minúsculas (validar) o mayúsculas (presentar el perfil) | [lower](https://docs.python.org/3/library/stdtypes.html#str.lower) · [upper](https://docs.python.org/3/library/stdtypes.html#str.upper) |
| `str.isdigit()` | Revisa que lo escrito sean solo números antes de convertirlo | [docs](https://docs.python.org/3/library/stdtypes.html#str.isdigit) |
| `str.startswith()` | Busca las recomendaciones que empiezan con el género favorito | [docs](https://docs.python.org/3/library/stdtypes.html#str.startswith) |
| `str.split()` | Separa cada línea del CSV por comas y cada recomendación por `:` | [docs](https://docs.python.org/3/library/stdtypes.html#str.split) |
| `open()` | Abre los archivos en modo lectura (`"r"`) o para agregar al final (`"a"`) | [docs](https://docs.python.org/3/library/functions.html#open) |
| `readline()` / `write()` | Leen la primera línea (títulos) del CSV y escriben en el archivo | [docs](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects) |
| `with` | Cierra el archivo automáticamente al terminar de usarlo | [docs](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement) |
| `try` / `except FileNotFoundError` | Evita que el programa truene si un archivo no existe | [docs](https://docs.python.org/3/library/exceptions.html#FileNotFoundError) |
| `time.sleep()` | Hace una pausa (cuenta regresiva y efecto de escritura) | [docs](https://docs.python.org/3/library/time.html#time.sleep) |
| f-strings (`f"..."`) | Meten variables dentro de un texto | [docs](https://docs.python.org/3/reference/lexical_analysis.html#f-strings) |

## Autor

Juan Juárez — Fundamentos de Programación.

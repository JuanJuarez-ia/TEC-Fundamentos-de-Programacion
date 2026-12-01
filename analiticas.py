# Explicacion de funciones externas utilizadas y referencias al API oficial de Python:
# time.sleep(segundos): Pausa la ejecucion del programa durante los segundos indicados para simular el tiempo de procesamiento en consola
#   Referencia API: https://docs.python.org/3/library/time.html#time.sleep
# round(numero, ndigits): Redondea valores flotantes
#   Referencia API: https://docs.python.org/3/library/functions.html#round
import time

ARCHIVO_DATOS = "database.csv"
ARCHIVO_RECOMENDACIONES = "recomendaciones.txt"

COLUMNA_EDAD = 1
COLUMNA_GENERO = 4
COLUMNA_MINUTOS = 5
TOTAL_COLUMNAS = 12

GENEROS = [
    "Clasica", "Country", "EDM", "Folk", "Gospel", "HipHop",
    "Jazz", "KPop", "Latina", "Lofi", "Metal", "Pop",
    "R&B", "Rap", "Rock", "Videojuegos"
]

GENEROS_BD = [
    "Classical", "Country", "EDM", "", "", "Hip-Hop",
    "Jazz", "", "", "", "Metal", "Pop",
    "R&B", "", "Rock", ""
]

NOMBRES_PERFILES = [
    "Energetico y Explosivo", "Urbano y Ritmico",
    "Relajado y de Enfoque", "Tradicional o Variado"
]


def escribir_lento(texto):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(0.02)
    print()


def calcular_porcentaje_dia(horas):
    porcentaje = (horas * 100) / 24
    return round(porcentaje, 2)


def calcular_horas_al_anio(horas):
    return horas * 365


def crear_matriz_perfiles(ans):
    matriz = [
        [ans[6], ans[14], ans[18], ans[15]],
        [ans[9], ans[17], ans[16], ans[12]],
        [ans[4], ans[13], ans[10], ans[19]],
        [ans[5], ans[7], ans[8], ans[11]]
    ]
    return matriz


def obtener_perfil(matriz, nombres):
    puntajes = []
    for fila in matriz:
        puntajes.append(sum(fila))
    indice_ganador = puntajes.index(max(puntajes))
    return nombres[indice_ganador]


def cargar_datos(nombre_archivo, genero_bd):
    minutos = []
    edades = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            archivo.readline()  # la primera linea son los titulos
            for linea in archivo:
                datos = linea.strip().split(",")
                if len(datos) == TOTAL_COLUMNAS:
                    if genero_bd == "" or datos[COLUMNA_GENERO] == genero_bd:
                        minutos.append(float(datos[COLUMNA_MINUTOS]))
                        edades.append(float(datos[COLUMNA_EDAD]))
    except FileNotFoundError:
        print(f"No se encontro el archivo {nombre_archivo}.")
    return minutos, edades


def calcular_promedio(valores):
    return sum(valores) / len(valores)


def entrenar_regresion(x, y):
    promedio_x = calcular_promedio(x)
    promedio_y = calcular_promedio(y)
    numerador = 0
    denominador = 0
    for i in range(len(x)):
        diferencia_x = x[i] - promedio_x
        diferencia_y = y[i] - promedio_y
        numerador = numerador + diferencia_x * diferencia_y
        denominador = denominador + diferencia_x ** 2
    if denominador == 0:
        pendiente = 0
    else:
        pendiente = numerador / denominador
    intercepto = promedio_y - pendiente * promedio_x
    return pendiente, intercepto


def predecir_edad(pendiente, intercepto, minutos): 
    return pendiente * minutos + intercepto


def estimar_edad(horas, fav_genre): 
    genero_bd = GENEROS_BD[fav_genre - 1]
    minutos, edades = cargar_datos(ARCHIVO_DATOS, genero_bd)

    # si su genero no esta, usamos a todas las personas
    if genero_bd != "" and len(edades) < 2:
        minutos, edades = cargar_datos(ARCHIVO_DATOS, "")

    if len(edades) < 2:
        return 0, 0

    pendiente, intercepto = entrenar_regresion(minutos, edades)
    edad = predecir_edad(pendiente, intercepto, horas * 60)
    return round(edad), len(edades)


def mostrar_recomendaciones(generofav): 
    encontradas = 0
    try:
        with open(ARCHIVO_RECOMENDACIONES, "r", encoding="utf-8") as archivo:
            for linea in archivo: 
                if linea.startswith(generofav + ":"): 
                    partes = linea.strip().split(":", 1)
                    print("- " + partes[1].strip())
                    encontradas = encontradas + 1
    except FileNotFoundError:
        print("El archivo de recomendaciones todavia no existe.")
    if encontradas == 0:
        print("Aun no hay recomendaciones registradas para este genero.")


def guardar_recomendacion(generofav): 
    propuesta = ""
    while propuesta == "":
        propuesta = input("\nDeja una recomendacion de cancion o artista "
                          "para este genero: ").strip()
        if propuesta == "":
            print("La recomendacion no puede estar vacia.") 
    with open(ARCHIVO_RECOMENDACIONES, "a", encoding="utf-8") as archivo:
        archivo.write(f"\n{generofav}: {propuesta}")
    print("Gracias! Tu recomendacion fue guardada.")


def informe(ans, fav_genre):
    horas = ans[0]

    # datos curiosos con operadores aritmeticos
    porcentaje = calcular_porcentaje_dia(horas)
    horas_anio = calcular_horas_al_anio(horas)
    dias_completos = horas_anio // 24
    escribir_lento(f"\nPasas {porcentaje}% de tu dia escuchando musica.")
    escribir_lento(f"Eso son {horas_anio} horas al año, como "
                   f"{dias_completos} dias completos sin parar!")

    # perfil musical con la matriz
    matriz_perfiles = crear_matriz_perfiles(ans)
    perfil_ganador = obtener_perfil(matriz_perfiles, NOMBRES_PERFILES)
    print("\n--- Analisis de tu Matriz de Personalidad Musical ---")
    print("Calculando las intersecciones de tus gustos, tu perfil "
          f"predominante es: {perfil_ganador.upper()}!")

    generofav = GENEROS[fav_genre - 1]
    print(f"\nTu genero favorito es {generofav}!")

    # estimacion de edad con regresion lineal 
    edad, personas = estimar_edad(horas, fav_genre)
    print("\n--- Estimacion de tu edad ---")
    if personas == 0:
        print("No se pudo estimar tu edad porque no hay datos.")
    else:
        print(f"Comparando tus minutos al dia con {personas} personas "
              "de la base de datos,")
        print(f"el modelo estima que tienes {edad} años.")

    # recomendaciones guardadas en el archivo de texto
    print("\nRecomendaciones de otros usuarios para este genero:")
    mostrar_recomendaciones(generofav)
    guardar_recomendacion(generofav)

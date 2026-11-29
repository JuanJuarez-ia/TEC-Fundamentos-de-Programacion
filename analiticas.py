import time

ARCHIVO_RECOMENDACIONES = "recomendaciones.txt"

GENEROS = [
    "Clasica", "Country", "EDM", "Folk", "Gospel", "HipHop",
    "Jazz", "KPop", "Latina", "Lofi", "Metal", "Pop",
    "R&B", "Rap", "Rock", "Videojuegos"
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


def obtener_perfil(matriz):
    puntajes = []
    for fila in matriz:
        puntajes.append(sum(fila))
    indice_ganador = puntajes.index(max(puntajes))
    return NOMBRES_PERFILES[indice_ganador]


def informe(ans, fav_genre):
    horas = ans[0]
    porcentaje = round((horas * 100) / 24, 2)
    horas_anio = horas * 365

    escribir_lento(f"\nPasas {porcentaje}% de tu dia escuchando musica.")
    escribir_lento(f"Eso son {horas_anio} horas al año escuchando musica!")

    matriz_perfiles = [
        [ans[6], ans[14], ans[18], ans[15]],
        [ans[9], ans[17], ans[16], ans[12]],
        [ans[4], ans[13], ans[10], ans[19]],
        [ans[5], ans[7], ans[8], ans[11]]
    ]

    perfil_ganador = obtener_perfil(matriz_perfiles)
    print("\n--- Analisis de tu Matriz de Personalidad Musical ---")
    print(f"Calculando las intersecciones de tus gustos, tu perfil predominante es: {perfil_ganador.upper()}!")

    if fav_genre > 0 and fav_genre <= 16:
        generofav = GENEROS[fav_genre - 1]
        print(f"\nTu genero favorito es {generofav}!")
        print("A continuacion te muestro recomendaciones de la comunidad para este genero:")

        encontradas = 0
        try:
            with open(ARCHIVO_RECOMENDACIONES, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    if linea.startswith(generofav + ":"):
                        partes = linea.strip().split(":", 1)
                        print("- " + partes[1].strip())
                        encontradas += 1
        except FileNotFoundError:
            print("Aun no existe el archivo de recomendaciones.")

        if encontradas == 0:
            print("Aun no hay recomendaciones registradas para este genero.")

        propuesta = input("\nDeja una recomendacion de cancion o artista para este genero: ").strip()
        if propuesta != "":
            with open(ARCHIVO_RECOMENDACIONES, "a", encoding="utf-8") as archivo:
                archivo.write(f"\n{generofav}: {propuesta}")
            print("Gracias! Tu recomendacion fue guardada.")
    else:
        print("\nTu genero favorito no es soportado :(")

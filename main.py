import pandas as pd
import time

df = pd.read_csv("database.csv")

def respuestas_user():
    respuestas = []

    respuestas.append(int(input("Cuantas horas pasas escuchando musica al dia?: ")))

    escucha_trabajo = input("Escuchas musica mientras trabajas o estudias? Yes/No: ").strip().lower()
    respuestas.append(1 if escucha_trabajo in ["yes", "y", "si", "s"] else 0)
    
    descubre_nueva = input("Frecuentemente descubres nueva musica? Yes/No: ").strip().lower()
    respuestas.append(1 if descubre_nueva in ["yes", "y", "si", "s"] else 0)
    
    idiomas_extra = input("Escuchas musica en idiomas no nativos al tuyo? Yes/No: ").strip().lower()
    respuestas.append(1 if idiomas_extra in ["yes", "y", "si", "s"] else 0)

    print("\nEn las siguientes preguntas podras responder del 1 al 4 siendo 1 'NUNCA' y 4 'Siempre'")

    generos_musicales = [
        "clasica", "country", "EDM", "folk", "gospel", "hip hop", 
        "jazz", "K pop", "latina", "lofi", "metal", "pop", 
        "R&B", "rap", "rock", "de videojuegos"
     ]

    for genero in generos_musicales:
        respuestas.append(int(input(f"Que tan frecuente escuchas musica de {genero}: ")))

    print("\nDe la siguiente lista, escribe el NUMERO de tu genero favorito:")
    print("1. Clasica   2. Country   3. EDM       4. Folk")
    print("5. Gospel    6. Hip hop   7. Jazz      8. K pop")
    print("9. Latina    10. Lofi     11. Metal    12. Pop")
    print("13. R&B      14. Rap      15. Rock     16. Videojuegos")

    fav_genre = int(input("\nCual es tu genero favorito? (Ingresa el numero): "))

    for i in range(1, 17):
        if i == fav_genre:
            respuestas.append(1)
        else:
            respuestas.append(0)
    return respuestas, fav_genre

def analiticas(ans, fav_genre):
    datocurioso = (ans[0]*24)/100
    show = f"\nPasas {datocurioso}% de tu dia escuchando musica "
    for letra in show:
        print(letra, end='')

    matriz_perfiles = [
        [ans[6], ans[14], ans[18], ans[15]],
        [ans[9], ans[17], ans[16], ans[12]],
        [ans[4], ans[13], ans[10], ans[19]], 
        [ans[5], ans[7], ans[8], ans[11]]    
    ]
    
    nombres_perfiles = ["Energetico y Explosivo", "Urbano y Ritmico", "Relajado y de Enfoque", "Tradicional o Variado"]
    puntajes = []
    
    for fila in matriz_perfiles:
        suma_fila = sum(fila)
        puntajes.append(suma_fila)
        
    indice_ganador = puntajes.index(max(puntajes))
    perfil_ganador = nombres_perfiles[indice_ganador]
    
    print(f"\n\n--- Analisis de tu Matriz de Personalidad Musical ---")
    print(f"Calculando las intersecciones de tus gustos, tu perfil predominante es: {perfil_ganador}!")

    if fav_genre > 0 and fav_genre <=16:
        recomendaciones = {"Clasica":[], "Country":[], "EDM":[], "Folk":[], "Gospel":[], "HipHop":[], "Jazz":[], "KPop":[], 
                                "Latina":[], "Lofi":[], "Metal":[], "Pop":[], "R&B":[], "Rap":[], "Rock":["Muse"], "Videojuegos":[]}
        generofav = list(recomendaciones.keys())[fav_genre-1]
        recomendados = recomendaciones[generofav][0]

        print(f"\nTu genero favorito es {generofav}!")
        print(f"A continuacion te muestro recomendaciones que la comunidad ha dejado sobre este genero:\n{recomendados}")
        propuesta = input("\nAhora porfavor deja alguna recomendacion de cancion, artista o album de este genero para la comunidad!: ")
        recomendaciones[generofav].append(propuesta)
    else:
        print("\nTu genero favorito no es soportado :(")


acabar = False

while acabar == False:
    lista, fav_genre = respuestas_user()

    print("\nProcesando tus respuestas...")
    for i in range(3, 0, -1):
        print(f"Cargando analíticas en {i}...")
        time.sleep(1)

    analiticas(lista, fav_genre)

    continuar = input("Desea continuar? y/n: ")
    if continuar == "n" or continuar == "N" or continuar == "no":
        acabar = True

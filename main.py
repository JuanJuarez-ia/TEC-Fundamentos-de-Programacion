import pandas as pd
import time
import analiticas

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

acabar = False

while acabar == False:
    lista, fav_genre = respuestas_user()

    print("\nProcesando tus respuestas...")
    for i in range(3, 0, -1):
        print(f"Cargando analíticas en {i}...")
        time.sleep(1)

    analiticas.informe(lista, fav_genre)

    continuar = input("Desea continuar? y/n: ")
    if continuar == "n" or continuar == "N" or continuar == "no":
        acabar = True

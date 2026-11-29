import time
import analiticas


def pedir_entero(mensaje, minimo, maximo):
    valido = False
    numero = 0
    while not valido:
        texto = input(mensaje).strip()
        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo and numero <= maximo:
                valido = True
            else:
                print(f"El numero debe estar entre {minimo} y {maximo}")
        else:
            print("Escribe solo un numero entero por favor")
    return numero


def pedir_si_no(mensaje):
    valido = False
    resultado = 0
    while not valido:
        texto = input(mensaje).strip().lower()
        if texto in ["yes", "y", "si", "s"]:
            resultado = 1
            valido = True
        elif texto in ["no", "n"]:
            resultado = 0
            valido = True
        else:
            print("Responde solo Yes o No, por favor.")
    return resultado


def respuestas_user():
    respuestas = []

    respuestas.append(pedir_entero(
        "Cuantas horas pasas escuchando musica al dia? (0-24): ", 0, 24))
    respuestas.append(pedir_si_no(
        "Escuchas musica mientras trabajas o estudias? Yes/No: "))
    respuestas.append(pedir_si_no(
        "Frecuentemente descubres nueva musica? Yes/No: "))
    respuestas.append(pedir_si_no(
        "Escuchas musica en idiomas no nativos al tuyo? Yes/No: "))

    print("\nEn las siguientes preguntas podras responder del 1 al 4 siendo 1 'NUNCA' y 4 'SIEMPRE'")

    generos_musicales = [
        "clasica", "country", "EDM", "folk", "gospel", "hip hop",
        "jazz", "K pop", "latina", "lofi", "metal", "pop",
        "R&B", "rap", "rock", "de videojuegos"
    ]

    for genero in generos_musicales:
        mensaje = f"Que tan frecuente escuchas musica {genero}? (1-4): "
        respuestas.append(pedir_entero(mensaje, 1, 4))

    print("\nDe la siguiente lista, escribe el NUMERO de tu genero favorito:")
    print("1. Clasica   2. Country   3. EDM       4. Folk")
    print("5. Gospel    6. Hip hop   7. Jazz      8. K pop")
    print("9. Latina    10. Lofi     11. Metal    12. Pop")
    print("13. R&B      14. Rap      15. Rock     16. Videojuegos")

    fav_genre = pedir_entero(
        "\nCual es tu genero favorito? (Ingresa el numero): ", 1, 16)

    return respuestas, fav_genre


acabar = False

while acabar == False:
    lista, fav_genre = respuestas_user()

    print("\nProcesando tus respuestas...")
    for i in range(3, 0, -1):
        print(f"Cargando analiticas en {i}...")
        time.sleep(1)

    analiticas.informe(lista, fav_genre)

    continuar = input("\nDesea continuar? y/n: ").strip().lower()
    if continuar == "n" or continuar == "no":
        acabar = True

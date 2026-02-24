meme_dict = {
            "CRINGE" and "cringe": "Algo excepcionalmente raro o embarazoso",
            "LOL" and "lol": "Una respuesta común a algo gracioso",
            "ROFL" and "rofl": "una respuesta a una broma",
            "SHEESH" and "sheesh": "ligera desaprobación",
            "CREEPY" and "creepy": "aterrador, siniestro",
            "AGGRO" and "aggro": "ponerse agresivo/enojado"
            }
print ("hola bienvenidos, hoy te enseñaremos los significado de cada palabra que algunos jovenes usan, asi que !!EMPEZEMOS!!😊")
print ("solo tienes 5 intentos")
for i in range (5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("lo siento escribiste mal o no hay ese significado 😥")

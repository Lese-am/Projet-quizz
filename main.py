capitales = {
    "France": "Paris",
    "Italie": "Rome",
    "Espagne": "Madrid",
    "Allemagne": "Berlin",
    "Japon": "Tokyo",
}

print("=== Quiz des capitales ===")

for pays, capitale in capitales.items():
    reponse = input("Quelle est la capitale de " + pays + " ? ")
    if reponse.strip().lower() == capitale.lower():
        print("Bravo !")
    else:
        print("Faux, la réponse était", capitale)
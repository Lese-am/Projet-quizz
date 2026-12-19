capitales = {
    "France": "Paris",
    "Italie": "Rome",
    "Espagne": "Madrid",
    "Allemagne": "Berlin",
    "Japon": "Tokyo",
}

print("=== Quiz des capitales ===")

score = 0
for pays, capitale in capitales.items():
    reponse = input("Quelle est la capitale de " + pays + " ? ")
    if reponse.strip().lower() == capitale.lower():
        print("Bravo !")
        score += 1
    else:
        print("Faux, la réponse était", capitale)

print("Score final :", score, "/", len(capitales))
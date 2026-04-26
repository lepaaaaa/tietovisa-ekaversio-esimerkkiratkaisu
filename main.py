# Turvalliset valinnat verkossa
# Esimerkkiratkaisu

uudelleen = "k"

while uudelleen == "k":
    pisteet = 0

    print("Turvalliset valinnat verkossa")
    input("Paina Enter aloittaaksesi...")

    print()
    print("1. Saat sähköpostin tuntemattomalta lähettäjältä, jossa pyydetään klikkaamaan linkkiä nopeasti. Mitä teet?")
    print("A: Klikkaan linkkiä heti")
    print("B: Tarkistan lähettäjän ja poistan viestin")
    print("C: Lähetän viestin kaverille")

    vastaus = input("Valitse A, B tai C: ").strip().upper()

    if vastaus == "B":
        print("Oikein!")
        pisteet += 1
    else:
        print("Väärin.")

    print()
    print("2. Kaveri pyytää salasanaasi, jotta voisi kirjautua puolestasi peliin. Mitä teet?")
    print("A: Annan salasanan, jos kyseessä on hyvä kaveri")
    print("B: En anna salasanaa kenellekään")
    print("C: Annan salasanan vain hetkeksi")

    vastaus = input("Valitse A, B tai C: ").strip().upper()

    if vastaus == "B":
        print("Oikein!")
        pisteet += 1
    else:
        print("Väärin.")

    print()
    print("3. Millainen on vahva salasana?")
    print("A: Oma nimi ja syntymävuosi")
    print("B: Lyhyt ja helppo sana")
    print("C: Pitkä salasana, jossa on erilaisia merkkejä")

    vastaus = input("Valitse A, B tai C: ").strip().upper()

    if vastaus == "C":
        print("Oikein!")
        pisteet += 1
    else:
        print("Väärin.")

    print()
    print("Peli päättyi.")
    print("Sait", pisteet, "/3 pistettä.")

    if pisteet == 3:
        print("Loistavaa! Sait kaikki oikein.")
    elif pisteet == 2:
        print("Hyvä! Osasit jo paljon.")
    else:
        print("Harjoittele vielä lisää.")

    print()
    uudelleen = input("Haluatko pelata uudelleen? (k/e): ").strip().lower()

    while uudelleen not in ["k", "e"]:
        uudelleen = input("Kirjoita k = kyllä tai e = ei: ").strip().lower()

print("Ohjelma päättyy.")

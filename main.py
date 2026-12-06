# sovellus kyselee käyttäjältäa lomamatkaan liittyviä mielytymyksiä. Käyttäjän antamien vaihtoehtojen perusteella sovellus suosittelee sopivia vaihtoehtoja.
import os

# Ohjelman peruslooppi, joka toistaa kyselyt niin kauan kuin käyttäjä haluaa tehdä uusia kyselyjä
while True:
    
    print("Tervetuloa Seiväsmatkat-sovellukseen!\n")
    print("Vastaa seuraaviin kysymyksiin, niin suosittelemme sinulle sopivaa lomamatkaa.")
    
    # Kysellään käyttäjän mieltymyksiä lomamatkasta ja tallennetaan ne muuttujiin
    lampotila = int(input("Mikä on toivomasi lämpötila lomakohteessa? "))
    matka_tyyppi = input("Haluatko rentoutua rannalla vai seikkailla kaupungissa? (ranta/kaupunki): ")
    budjetti = input("Mikä on toivomasi budjetti lomamatkalle? (Halpa/Keskihintainen/Kallis): ")

    # Määritellään ehtorakenteet lomakohteiden suosituksille käyttäjän syötteen perusteella

    # Ehtorakenne kohteille joiden lämpötila on 25 astetta tai yli
    if lampotila >= 25 and matka_tyyppi == "ranta" and budjetti == "halpa":
        print("Suosittelemme kohdetta: Agya Napa, Kypros. Siellä voit nauttia auringosta ja rannasta.")
    elif lampotila < 25 and matka_tyyppi == "kaupunki" and budjetti == "keskihintainen":
        print("Suosittelemme kohdetta: Rooma, Italia. Siellä voit nauttia kaupungin nähtävyyksistä ja kulttuurista.")
    else:
        print("Suosittelemme joustavaa lomavaihtoehtoa, joka sopii toiveisiisi.")


    # Kysytään käyttäjältä, haluaako hän etsiä sopivaa lomamatkaa uudelleen. jos ei, ohjelma lopetetaan. 
    # Jos kyllä, ohjelma jatkaa loopin alusta (Vanhat syötteet poistetaan näytöltä)
    jatka = input("Haluatko etsiä sopivaa lomamatkaa uudelleen? (kyllä/ei): ")
    if jatka.lower() != "kyllä":
        break

    os.system('cls')



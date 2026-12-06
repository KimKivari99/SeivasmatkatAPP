# sovellus kyselee käyttäjältäa lomamatkaan liittyviä mielytymyksiä. Käyttäjän antamien vaihtoehtojen perusteella sovellus suosittelee sopivia vaihtoehtoja.
import os
import time

# Ohjelman peruslooppi, joka toistaa kyselyt niin kauan kuin käyttäjä haluaa tehdä uusia kyselyjä
while True:
    
    print("Tervetuloa Seiväsmatkat-sovellukseen!\n")
    print("Vastaa seuraaviin kysymyksiin, niin suosittelemme sinulle sopivaa lomamatkaa.\n")
    
    # Kysellään käyttäjän mieltymyksiä lomamatkasta ja tallennetaan ne muuttujiin
    lampotila = int(input("Mikä on toivomasi lämpötila lomakohteessa? "))
    budjetti = input("Mikä on toivomasi budjetti lomamatkalle? (Halpa/Keskihintainen/Kallis):")
    print(" ")

    # Määritellään ehtorakenteet lomakohteiden suosituksille käyttäjän syötteen perusteella
    if lampotila < 25:
        print("Huomioithan, että rantakohteet eivät ole saatavilla, mikäli kohteen lämpötila on alle 25 astetta.\n")
        print("Valikoimassamme on saatavilla rantakohteiden lisäksi muita kohteita, kuten kaupunkilomia ja aktiviteettipohjaisia elämyksiä.\n")

    if lampotila >= 25:
        matka_tyyppi = input("Haluatko rentoutua rannalla vai seikkailla kaupungissa? (ranta/kaupunki): ")
        # Ehtorakenne kohteille joiden lämpötila on 25 astetta tai yli
        if lampotila >= 25 and budjetti == "halpa" and matka_tyyppi == "ranta":
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Agya Napa, Kypros. Siellä voit nauttia auringosta ja rannasta.")
        elif lampotila >= 25 and budjetti == "keskihintainen" and matka_tyyppi == "kaupunki":
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Rooma, Italia. Siellä voit nauttia kaupungin nähtävyyksistä ja kulttuurista.")
        else:
            time.sleep(2)
            os.system('cls')
            print("Valitettavasti emme löytäneet sopivaa lomakohdetta antamiesi kriteerien perusteella.")


    # Ehtorakenne kohteille joiden lämpötila on 10-15 astetta
    if 10 <= lampotila <= 15 and budjetti == "halpa":
        time.sleep(4)
        os.system('cls')
        print("Suosittelemme kohdetta: Berliini, Saksa. Siellä voit nauttia kaupungin historiallisesta arkkitehtuurista.")
    elif 10 <= lampotila <= 15 and budjetti == "keskihintainen":
        time.sleep(4)
        os.system('cls')
        print("Suosittelemme kohdetta: Praha, Tšekki. Siellä voit nauttia kaupungin kulttuurista ja keskihintaisesta lomasta.")
    elif 10 <= lampotila <= 15 and budjetti == "kallis":
        time.sleep(4)
        os.system('cls')
        print("Suosittelemme kohdetta: Wien, Itävalta. Siellä voit nauttia kaupungin kulttuurista ja kalliista lomasta.")

   

    # Kysytään käyttäjältä, haluaako hän etsiä sopivaa lomamatkaa uudelleen. jos ei, ohjelma lopetetaan. 
    # Jos syöyte on kyllä, ohjelma jatkaa loopin alusta (Vanhat syötteet poistetaan näytöltä)
    jatka = input("\nHaluatko etsiä sopivaa lomamatkaa uudelleen? (kyllä/ei): ")
    if jatka.lower() != "kyllä":
        print("Kiitos käytöstä! Ohjelma sulkeutuu.")
        break
    time.sleep(2)
    os.system('cls')



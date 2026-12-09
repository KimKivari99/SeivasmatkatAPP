# sovellus kyselee käyttäjältäa lomamatkaan liittyviä mielytymyksiä. Käyttäjän antamien vaihtoehtojen perusteella sovellus suosittelee sopivia vaihtoehtoja.

# Tuodaan tarvittavat kirjastot time ja os viiveen asettamiseen ja ruudun tyhjentämiseen käyttökokemuksen sujuvuuden hallintaa varten
import os
import time
# Tuodaan webbrowser-kirjasto, joka mahdollistaa lisätietojen avaamisen selaimessa
import webbrowser

# Ohjelman peruslooppi, joka toistaa kyselyt niin kauan kuin käyttäjä haluaa tehdä uusia kyselyjä
while True:
    
    print("Tervetuloa Seiväsmatkat-sovellukseen!\n")
    print("Vastaa seuraaviin kysymyksiin, niin suosittelemme sinulle sopivaa lomamatkaa.\n")
    
    # Kysellään käyttäjän mieltymyksiä lomamatkasta ja tallennetaan ne muuttujiin
    # Virheenkorjaus sallii lämpötilan syöttämisen vain numerona, jos käyttäjä syöttää muun kuin kokonaisluvun, ohjelma pyytää syötteen uudelleen
    try:
        lampotila = int(input("Mikä on toivomasi lämpötila lomakohteessa? (°C): "))
        budjetti = input("Mikä on toivomasi budjetti lomamatkalle? (Halpa <500€ / Keskihintainen 500-1000€ / Kallis >1000€): ")
        print(" ")
    except ValueError:
        os.system('cls')
        print("Virheellinen syöte. Anna lämpötila kokonaislukuna.")
        time.sleep(2)
        os.system('cls')
        continue

    # Muutetaan budjetti pieniksi kirjaimiksi vertailua varten
    if budjetti.lower() not in ["halpa", "keskihintainen", "kallis"]:
        os.system('cls')
        print("Virheellinen syöte. Anna budjetti muodossa Halpa, Keskihintainen tai Kallis.")
        time.sleep(2)
        os.system('cls')
        continue
    # Määritellään ehtorakenteet lomakohteiden suosituksille käyttäjän syötteen perusteella

    # Jos lämpötila on alle 25 astetta, näytetään varoitus ja vaihtoehtoja muille lomatyypeille
    if lampotila < 25:
        time.sleep(2)
        os.system('cls')
        print("Huomioithan, että rantakohteet eivät ole saatavilla, mikäli kohteen lämpötila on alle 25 astetta.\n")
        print("Valikoimassamme on saatavilla rantakohteiden lisäksi muita kohteita, kuten kaupunkilomia ja aktiviteettipohjaisia elämyksiä.\n")

    # Ehtorakenne kohteille joiden lämpötila on 25 astetta tai yli
    if lampotila >= 25:
        os.system('cls')
        print("Ladataan lisäkysymyksiä...")
        time.sleep(2)
        os.system('cls')
        matka_tyyppi = input("Haluatko rentoutua rannalla vai seikkailla kaupungissa? (ranta/kaupunki): ")
        if lampotila >= 25 and budjetti == "halpa" and matka_tyyppi == "ranta":
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Agya Napa, Kypros. Siellä voit nauttia auringosta ja rannasta.")
        elif lampotila >= 25 and budjetti == "keskihintainen" and matka_tyyppi == "kaupunki":
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Rooma, Italia. Siellä voit nauttia kaupungin nähtävyyksistä ja kulttuurista.")
        else:
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Valitettavasti emme löytäneet sopivaa lomakohdetta antamiesi kriteerien perusteella.")


    # Ehtorakenne kohteille joiden lämpötila on 10-15 astetta
    if 10 <= lampotila <= 24 and budjetti == "halpa":
        time.sleep(2)
        os.system('cls')
        print("Ladataan kohdetta...")
        time.sleep(2)
        os.system('cls')
        print("Suosittelemme kohdetta: Berliini, Saksa. Siellä voit nauttia kaupungin historiallisesta arkkitehtuurista.")
    elif 10 <= lampotila <= 24 and budjetti == "keskihintainen":
        time.sleep(2)
        os.system('cls')
        print("Ladataan kohdetta...")
        time.sleep(2)
        os.system('cls')
        print("Suosittelemme kohdetta: Lontoo, Iso-Britannia. Voit käydä esimerkiksikatsomassa Big benia ja muita kaupungin nähtävyyksiä.")
    elif 10 <= lampotila <= 24 and budjetti == "kallis":
        time.sleep(2)
        os.system('cls')
        print("Ladataan kohdetta...")
        time.sleep(2)
        os.system('cls')
        print("Suosittelemme kohdetta: Wien, Itävalta. Siellä voit nauttia kaupungin kulttuurista ja kalliista lomasta.")

    # Ehtorakenne kohteille joiden lämpötila on alle 10 astetta
    # Jos lämpötila on alle 10 astetta, kysytään käyttäjältä haluaako hän mennä laskettelemaan
    # Jos käyttäjä vastaa kyllä, kohde on laskettelukohde, muussa tapauksessa kohde on Reyjavik
    if lampotila < 10:
        time.sleep(5)
        os.system('cls')
        print("Ladataan lisäkysymyksiä...")
        time.sleep(2)
        os.system('cls')
        lasketellaanko = input("Haluatko mennä laskettelemaan? (kyllä/ei): ")
        if lasketellaanko == "kyllä":
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Crans-Montana, Sveitsi. Siellä voit nauttia laskettelusta ja talviurheilusta.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://www.myswitzerland.com/en/destinations/crans-montana/") 
        else:
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Reykjavik, Islanti. Voit käydä kokememassa kuumat lähteet ja jäätiköt.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://reykjaviktips.com/?gad_source=1&gad_campaignid=18729246941&gclid=CjwKCAiAleTYBhA6EiwA9YSDKXQJGtmaKgwWCrziNriZtnPJbKjxrJd0lRnIsPl10Q3O3KSx6QCc6RoCzr4QAvD_BwE")

    # Kysytään käyttäjältä, haluaako hän etsiä sopivaa lomamatkaa uudelleen. jos ei, ohjelma lopetetaan. 
    # Jos syöyte on kyllä, ohjelma jatkaa loopin alusta (Vanhat syötteet poistetaan näytöltä)
    jatka = input("\nHaluatko etsiä sopivaa lomamatkaa uudelleen? (kyllä/ei): ")
    if jatka.lower() != "kyllä":
        time.sleep(2)
        os.system('cls')
        print("Kiitos käytöstä! Ohjelma sulkeutuu.")
        print("®Seiväsmatkat JN & KK foundation")
        time.sleep(2)
        os.system('cls')
        break
    time.sleep(2)
    os.system('cls')
    print("Ladataan...")
    time.sleep(2)
    os.system('cls')



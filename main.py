# sovellus kyselee käyttäjältäa lomamatkaan liittyviä mielytymyksiä. Käyttäjän antamien vaihtoehtojen perusteella sovellus suosittelee sopivia vaihtoehtoja.

# Tuodaan tarvittavat kirjastot time ja os viiveen asettamiseen ja ruudun tyhjentämiseen käyttökokemuksen sujuvuuden hallintaa varten
import os
import time
# Tuodaan webbrowser-kirjasto, joka mahdollistaa lisätietojen avaamisen selaimessa
import webbrowser

# Ohjelman peruslooppi, joka toistaa kyselyt niin kauan kuin käyttäjä haluaa tehdä uusia kyselyjä
while True:
    
    print("Tervetuloa Seiväsmatkat-sovellukseen!\n")
    print("Vastaa seuraaviin kysymyksiin, niin suosittelemme sinulle sopivaa lomakohdetta.\n")
    
    # Kysellään käyttäjän mieltymyksiä lomamatkasta ja tallennetaan ne muuttujiin
    # Virheenkorjaus sallii lämpötilan syöttämisen vain numerona, jos käyttäjä syöttää muun kuin kokonaisluvun, ohjelma pyytää syötteen uudelleen
    try:
        keskilampotila = int(input("Mikä on toivomasi keskilämpötila lomakohteessa? (°C): "))
        print(" ")
    except ValueError:
        os.system('cls')
        print("Virheellinen syöte. Anna keskilämpötila kokonaislukuna.")
        time.sleep(2)
        os.system('cls')
        continue

    # Määritellään ehtorakenteet lomakohteiden suosituksille käyttäjän syötteen perusteella

    # Jos keskilämpötila on alle 16 astetta, näytetään varoitus ja vaihtoehtoja muille lomatyypeille
    if keskilampotila < 16:
        time.sleep(2)
        os.system('cls')
        print("Huomioithan, että rantakohteet eivät ole saatavilla, mikäli kohteen keskilämpötila on alle 16 astetta.\n")
        print("Valikoimassamme on saatavilla rantakohteiden lisäksi muita kohteita, kuten kaupunkilomia ja aktiviteettipohjaisia elämyksiä.\n")

    # Ehtorakenne kohteille joiden keskilämpötila on 16 astetta tai yli
    if keskilampotila >= 16:
        os.system('cls')
        print("Ladataan lisäkysymyksiä...")
        time.sleep(2)
        os.system('cls')
        matka_tyyppi = input("Haluatko rentoutua rannalla vai seikkailla kaupungissa? (ranta/kaupunki): ")
        if keskilampotila >= 16 and matka_tyyppi == "ranta":
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Ayia Napa, Kypros. Siellä voit nauttia auringosta ja rannasta.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://ayianapa.net/blog/")
        elif keskilampotila >= 16 and matka_tyyppi == "kaupunki":
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Rooma, Italia. Siellä voit nauttia kaupungin nähtävyyksistä ja kulttuurista.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://www.rome.net")
        else:
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Valitettavasti emme löytäneet sopivaa lomakohdetta antamiesi kriteerien perusteella.")


    # Ehtorakenne kohteille joiden keskilämpötila on 10-15 astetta
    if 10 <= keskilampotila <= 15:
        time.sleep(10)
        os.system('cls')
        print("Ladataan lisäkysymyksiä...")
        time.sleep(2)
        os.system('cls')
        budjetti = input("Mikä on toivomasi budjetti lomamatkalle? (Edullinen <1000€ / Keskihintainen 1000-2000€ / Premium >2000€): ")

    # Muutetaan budjetti pieniksi kirjaimiksi vertailua varten
        if budjetti.lower() not in ["edullinen", "keskihintainen", "premium"]:
            os.system('cls')
            print("Virheellinen syöte. Anna budjetti muodossa Edullinen, Keskihintainen tai Premium.")
            time.sleep(2)
            os.system('cls')
            continue

        if 10 <= keskilampotila <= 15 and budjetti == "edullinen":
            time.sleep(2)
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Berliini, Saksa. Siellä voit nauttia kaupungin historiallisesta arkkitehtuurista.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://www.visitberlin.de/en") 
        elif 10 <= keskilampotila <= 15 and budjetti == "keskihintainen":
            time.sleep(2)
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Lontoo, Iso-Britannia. Voit käydä esimerkiksi katsomassa Big Benia ja muita kaupungin nähtävyyksiä.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://www.visitlondon.com") 
        elif 10 <= keskilampotila <= 15 and budjetti == "premium":
            time.sleep(2)
            os.system('cls')
            print("Ladataan kohdetta...")
            time.sleep(2)
            os.system('cls')
            print("Suosittelemme kohdetta: Wien, Itävalta. Siellä voit nauttia kaupungin kulttuurista ja laadukkaasta lomasta.")
            lisatietoja = input("Haluatko lisätietoja kohteesta? (kyllä/ei): ")
            if lisatietoja.lower() == "kyllä":
                webbrowser.open("https://www.wien.info/en") 

    # Ehtorakenne kohteille joiden keskilämpötila on alle 10 astetta
    # Jos keskilämpötila on alle 10 astetta, kysytään käyttäjältä haluaako hän mennä laskettelemaan
    # Jos käyttäjä vastaa kyllä, kohde on laskettelukohde, muussa tapauksessa kohde on Reyjavik
    if keskilampotila < 10:
        time.sleep(10)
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
                webbrowser.open("https://reykjaviktips.com/?gad_source=1&gad_campaignid=18729246941&gclid=CjwKCAiAleTYBhA6EiwA9YSDKXQJGtmaKgwWCrziNriZt" \
                "nPJbKjxrJd0lRnIsPl10Q3O3KSx6QCc6RoCzr4QAvD_BwE")

    # Kysytään käyttäjältä, haluaako hän etsiä sopivaa lomakohdetta uudelleen. jos ei, ohjelma lopetetaan. 
    # Jos syöyte on kyllä, ohjelma jatkaa loopin alusta (Vanhat syötteet poistetaan näytöltä)
    jatka = input("\nHaluatko etsiä sopivaa lomakohdetta uudelleen? (kyllä/ei): ")
    if jatka.lower() != "kyllä":
        time.sleep(2)
        os.system('cls')
        print("Kiitos sovelluksen käytöstä! Toivottavasti löysit mieleisesi lomakohteen.\nSaat matkan varattua osoitteessa: seivasmatkat.fi\n\nOhjelma sulkeutuu.")
        print()
        print("®Seiväsmatkat JN & KK foundation")
        time.sleep(8)
        os.system('cls')
        break
    time.sleep(2)
    os.system('cls')
    print("Ladataan...")
    time.sleep(2)
    os.system('cls')



# SeiväsmatkatAPP

# Työmäärän jakautuminen

- Designer and QA-Lead - JN
- Developer - KK

Projektin teko alkoi viestien välityksellä suoritetulla ideoinnilla, jota jatkettiin yhteisessä Teams-palaverissa. Jesse rakensi vuokaavion käytyjen keskustelujen pohjalta, jota hyödyntäen Kim ohjelmoi sovelluksen ensimmäisen version. Jesse suoritti koodin tarkistuksen ja teki tarvittavat muokkaukset, jotka käytiin yhdessä läpi Teams-palaverissa. Ohjelmoinnin aikana syntyneet kehitysideat täydennettiin vuokaavioon ja projektin raportti kirjattiin yhteistyössä.

## Sisällysluettelo

- [Tietoa sovelluksesta](#tietoa-sovelluksesta)
- [Kuvakaappaukset](#kuvakaappaukset)
- [Teknologiat](#teknologiat)
- [Asennus](#asennus)
- [Suunnitelma / Vuokaavio](#suunnittelu)
- [Tila](#tila)
- [Lähteet ja tekijät](#lähteet-ja-tekijät)
- [Lisenssi](#lisenssi)

## Tietoa sovelluksesta

SeiväsmatkatAPP on jatkumoa tietokannan suunnittelu ja toteutus kursilla toteuttamallemme kuvitteellisen (toistaiseksi) matkatoimiston varausjärjestelmän tietokannalle. SeiväsmatkatAPP ei kuitenkaan ole matkatoimiston varausjärjestelmä, vaan alustava asiakkaan ja matkatoimiston välinen rajapinta, jonka kautta matkailija voi löytää tietoa potentiaalisista lomakohteista vapaamuotoisesti mieltymyksiensä mukaan sitoutumatta millään tavoin vielä asiakas- tai maksusuhteeseen.

Pähkinänkuoressa sovellus siis kyselee käyttäjältä lomamatkaan liittyviä mieltymyksiä ja niiden perusteella suosittelee käyttäjälle potentiaalista matkakohdetta Seiväsmatkojen tarjonnasta. Mikäli käyttäjä haluaa lisätietoa kohteesta, sovellus avaa verkkoselaimen kautta suositellun kohteen travelguide-sivuston. Kohteiden kysely jatkuu niin kauan, kuin käyttäjä haluaa.

# Kuvakaappaukset

- Sovelluksen aloitusnäyttö ![sovelluksen aloitusnäyttö](screenshots/aloitusnaytto.png)
- Sovelluksen kysely budjetista ![sovelluksen kysely budjetista](screenshots/budjetti.png)
- Sovelluksen suosittelema kohde ![sovelluksen suosittelema kohde](screenshots/kohde_1.png)
- Sovelluksen kysely laskettelusta ![sovelluksen kysely laskettelusta](screenshots/laskettelú.png)
- Sovelluksen huomio rantakohteista ![sovelluksen huomio rantakohteista](screenshots/rantakohteet.png)
- Sovelluksen kysely ranta vai kaupunki ![sovelluksen kysely ranta vai kaupunki](screenshots/rantavaikaupunki.png)
- Sovelluksen kysely uudesta kohteesta ![sovelluksen kysely uudesta kohteesta](screenshots/uudelleenko.png)
- Sovelluksen lopetusnäyttö ![sovelluksen lopetusnäyttö](screenshots/lopetusnaytto.png)

# Teknologiat

Python on sovelluksen toteuttamiseen käytetty ohjelmointikieli. Sovelluksessa on käytetty kolmea Pythonin omaa kirjastoa: os, time ja webbrowser.

# Asennus

1. Avaa SeivasmatkatAppin Github repositorio
2. Klikkaa vihreästä Code-painikkeesta, ja klikkaa kohtaa "Download Zip", josta saat ladattua sovelluksen. (Vaihtoehtoisesti voit myös kloonata repositorion) [Ohjeitus Github repostitorion kloonaamiseen](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
3. Navigoi kansioon, johon latasit Zip-tiedoston, ja pura se haluamaasi sijaintiin.
4. Navigoi purettuun kansioon (tai kansioon johon kloonasit repositorion), ja aja tiedosto: SeivasmatkatAPP.bat
5. Ohjelman käyttöliittymä avautuu konsoliin ja voit alkaa etsiä mieluisia matkakohteita

## Suunnittelu

Sovelluksen suunnittelun pohjana toimi aiemman tietokantatehtävän yhteydessä käsitellyt lomamatkan varaamisen kannalta keskeiset tiedot. Näitä tietoja lähdettiin soveltamaan suuntaan, joka helpottaisi käyttäjän varausprosessia. Tämän myötä syntyi ajatus sovelluksesta, joka tarjoaa käyttäjälle lomamatkavaihtoehtoja yksinkertaisiin kysymyksiin vastaamalla.

Sovelluksen toimintaa hahmoteltiin vuokaavion avulla, jossa pyrittiin löytämään loogisesti etenevä kysymysten rakenne ja vastausten perusteella haarautuva ehtorakenne. Vuokaaviota hyödynnettiin ohjelmoinnin ensimmäisen version pohjana. Ohjelmoinnin aikana syntyneitä ideoita täydennettiin toteutukseen ja päivitettiin vuokaavioon.

## Tila

SeiväsmatkatAPP on saavuttanut toisen betavaiheen.

## Lähteet ja tekijät

JN & KK foundation

## Lisenssi

MIT-lisenssi © Kim Kivari ja Jesse Nyman
https://github.com/KimKivari99/SeivasmatkatAPP

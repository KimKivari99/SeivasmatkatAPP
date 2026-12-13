# SeiväsmatkatAPP

## Demo-linkki:

Demo video OneDrivessa. Videon katsominen mahdollista organisaation tunnuksilla. Huomio: Videota on hieman nopeutettu. [OneDrive](https://laureauas-my.sharepoint.com/personal/jen00062_laurea_fi/_layouts/15/stream.aspx?id=%2Fpersonal%2Fjen00062%5Flaurea%5Ffi%2FDocuments%2FJesse%20ja%20Kim%20pariteht%C3%A4v%C3%A4t%2FOhjelmoinnin%20perusteet%2FSeivasmatkatApp%5Fdemo%2Emp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E5720b296%2D21d0%2D4a68%2D8fe1%2D29f918885117&ct=1797167805555&or=Teams%2DHL&ga=1&LOF=1&share=cQoQRXXjh1z7SrbioeOgeVSwEgUDi6h5ZeoerDHM7Gp6DCqKHQ)

# Työmäärän jakautuminen

- Designer and QA-Lead - JN
- Developer - KK

Projektin teko alkoi viestien välityksellä suoritetulla ideoinnilla, jota jatkettiin yhteisessä Teams-palaverissa. Jesse rakensi vuokaavion käytyjen keskustelujen pohjalta, jota hyödyntäen Kim ohjelmoi sovelluksen ensimmäisen version. Jesse suoritti koodin tarkistuksen ja teki tarvittavat muokkaukset, jotka käytiin yhdessä läpi Teams-palaverissa. Ohjelmoinnin aikana syntyneet kehitysideat täydennettiin vuokaavioon ja projektin raportti kirjattiin yhteistyössä.

# Sisällysluettelo

- [Tietoa sovelluksesta](#tietoa-sovelluksesta)
- [Kuvakaappaukset](#kuvakaappaukset)
- [Teknologiat](#teknologiat)
- [Asennus](#asennus)
- [Suunnitelma / Vuokaavio](#suunnittelu)
- [Tila](#tila)
- [Lähteet ja tekijät](#lähteet-ja-tekijät)
- [Lisenssi](#lisenssi)

# Tietoa sovelluksesta

SeiväsmatkatAPP on jatkumoa tietokannan suunnittelu ja toteutus kursilla toteuttamallemme kuvitteellisen (toistaiseksi) matkatoimiston varausjärjestelmän tietokannalle. SeiväsmatkatAPP ei kuitenkaan ole matkatoimiston varausjärjestelmä, vaan alustava asiakkaan ja matkatoimiston välinen rajapinta, jonka kautta matkailija voi löytää tietoa potentiaalisista lomakohteista vapaamuotoisesti mieltymyksiensä mukaan sitoutumatta millään tavoin vielä asiakas- tai maksusuhteeseen.

Pähkinänkuoressa sovellus siis kyselee käyttäjältä lomamatkaan liittyviä mieltymyksiä ja niiden perusteella suosittelee käyttäjälle potentiaalista matkakohdetta Seiväsmatkojen tarjonnasta. Mikäli käyttäjä haluaa lisätietoa kohteesta, sovellus avaa verkkoselaimen kautta suositellun kohteen travelguide-sivuston. Kohteiden kysely jatkuu niin kauan, kuin käyttäjä haluaa.

# Kuvakaappaukset

- Kysytään käyttäjältä mieluisaa lämpötilaa kohteessa (aloitusnäyttö): ![sovelluksen aloitusnäyttö](screenshots/aloitusnaytto.png)
- Kysytään käyttäjältä budjettia: ![sovelluksen kysely budjetista](screenshots/budjetti.png)
- Sovelluksen suosittelema esimerkkikohde: ![sovelluksen suosittelema kohde](screenshots/kohde_1.png)
- Kysytään, haluaisiko käyttäjä lasketella kohteessa: ![sovelluksen kysely laskettelusta](screenshots/laskettelu.png)
- Tuodaan käyttäjälle ilmi tärkeää tietoa rantakohteista: ![sovelluksen huomio rantakohteista](screenshots/rantakohteet.png)
- Kysytään käyttäjältä, missä loma mieluummin vietetään: ![sovelluksen kysely ranta vai kaupunki](screenshots/rantavaikaupunki.png)
- Kysytään käyttäjältä, mikäli tämä haluaa etsiä uutta kohdetta: ![sovelluksen kysely uudesta kohteesta](screenshots/uudelleenko.png)
- Sovelluksen lopetusnäyttö: <br /> ![sovelluksen lopetusnaytto](screenshots/lopetusnaytto.png)

# Teknologiat

Python on sovelluksen toteuttamiseen käytetty ohjelmointikieli. Sovelluksessa on käytetty kolmea Pythonin omaa kirjastoa: os, time ja webbrowser. Kirjastoa time ja os käytetään viiveen asettamiseen ja ruudun tyhjentämiseen käyttökokemuksen selkeyttä ja sujuvuutta varten. Kirjastoa webbrowser taas käytetään avaamaan lisätiedot käyttäjälle suositellusta kohteesta selaimessa. Lisäksi sovellus hyödyntää Windows-skriptausta: .bat-tiedosto käynnistää PowerShell-skriptin (.ps1), joka avaa sovelluksen käyttöliittymän konsolissa. Ratkaisuun päädyttiin, jotta sovelluksen käynnistäminen olisi mahdollisimman helppoa.

# Asennus

1. Avaa SeivasmatkatAppin Github repositorio
2. Klikkaa vihreästä Code-painikkeesta, ja klikkaa kohtaa "Download Zip", josta saat ladattua sovelluksen. (Vaihtoehtoisesti voit myös kloonata repositorion) [Ohjeitus Github repostitorion kloonaamiseen](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
3. Navigoi kansioon, johon latasit Zip-tiedoston, ja pura se haluamaasi sijaintiin.
4. Navigoi purettuun kansioon (tai kansioon johon kloonasit repositorion), ja aja tiedosto: SeivasmatkatAPP.bat
5. Ohjelman käyttöliittymä avautuu konsoliin ja voit alkaa etsiä mieluisia matkakohteita

# Suunnittelu

Sovelluksen suunnittelun pohjana toimi aiemman tietokantatehtävän yhteydessä käsitellyt lomamatkan varaamisen kannalta keskeiset tiedot. Näitä tietoja lähdettiin soveltamaan suuntaan, joka helpottaisi käyttäjän varausprosessia. Tämän myötä syntyi ajatus sovelluksesta, joka tarjoaa käyttäjälle lomamatkavaihtoehtoja yksinkertaisiin kysymyksiin vastaamalla.

Sovelluksen toimintaa hahmoteltiin vuokaavion avulla, jossa pyrittiin löytämään loogisesti etenevä kysymysten rakenne ja vastausten perusteella haarautuva ehtorakenne. Vuokaaviota hyödynnettiin ohjelmoinnin ensimmäisen version pohjana. Ohjelmoinnin aikana syntyneitä ideoita täydennettiin toteutukseen ja päivitettiin vuokaavioon.

![vuokaavio](screenshots/vuokaavio.png)

# Tila

SeiväsmatkatAPP on saavuttanut toisen betavaiheen.

# Lähteet ja tekijät

## Python moduulien hyödyntäminen

- [Python time](https://www.geeksforgeeks.org/python/sleep-in-python/)
- [Python os](https://www.geeksforgeeks.org/python/clear-screen-python/)
- [Python webbrowser](https://www.geeksforgeeks.org/python/sleep-in-python/)

## Ohjeistukset lisensseihin

- [Lisenssin valinta](https://opensource.guide/legal/#which-open-source-license-is-appropriate-for-my-project)
- [Lisenssin aktivointi Githubissa](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-license-to-a-repository)

## Kohteiden lisätiedot

- [Matkaopas Ayia Napa, Kypros](https://ayianapa.net/blog/)
- [Matkaopas Rooma, Italia](https://www.rome.net)
- [Matkaopas Berliini, Saksa](https://www.visitberlin.de/en)
- [Matkaopas Lontoo, Englanti](https://www.visitlondon.com)
- [Matkaopas Wien, Itävalta](https://www.wien.info/en)
- [Matkaopas Crans Montana, Sveitsi](https://www.myswitzerland.com/en/destinations/crans-montana/)
- [Matkaopas Reykjavik, Islanti](https://reykjaviktips.com/?gad_source=1&gad_campaignid=18729246941&gclid=CjwKCAiAleTYBhA6EiwA9YSDKXQJGtmaKgwWCrziNriZtnPJbKjxrJd0lRnIsPl10Q3O3KSx6QCc6RoCzr4QAvD_BwE)

## Tekoälyn käyttö

- Tekoälyä (Github-Copilot) on käytetty sovelluksen commit-viestien generoimiseen.

# Lisenssi

MIT-lisenssi © Kim Kivari ja Jesse Nyman
https://github.com/KimKivari99/SeivasmatkatAPP

# Café Krijnen – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/cafe-krijnen/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/cafe-krijnen/)**

![cafe-krijnen](renders/geheel.png)

Café Krijnen, Dubbelstraat 88 op de hoek met Klein Weike in Bergen op Zoom. Bouwjaar 1880 volgens het gebouwenregister en al sinds 1 mei 1940 een café van de familie Krijnen. Een laag hoekhuis met donkere dakpannen, twee dakkapellen en groen-wit gestreepte luifels. Het model toont de buitenkant met het terras. Het interieur zit er niet in.

- `model/Cafe_Krijnen.FCStd` – mm, x = oost, y = noord, z = 0 = NAP +5,06 m, oorsprong = hart van de BAG-omtrek.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`.

## Bronnen
Foto's van bezoekers en kranten (alleen bekeken en opgemeten, niet opgenomen), laserhoogte, luchtfoto's en het gebouwenregister. De volledige lijst met makers, licenties en ophaaldatum staat in [`referentie/RECHTEN.md`](referentie/RECHTEN.md).

## Maten
- Omtrek: gebouwenregister (BAG). Dakvorm en hoogten: laserhoogte (AHN).
- Gevels: twee kleine foto's van de hoek samen teruggerekend. Reken op 5 tot 10 cm.
- Zonnepanelen, lichtkoepel en pijpen: luchtfoto's van 2024 en 2025.

## Aangenomen
- De hoogte van de ramen achter de luifels, en de indeling van het tweede winkelraam in de Dubbelstraat.
- De achterkant en de rechterzijde; die zijn op geen foto te zien.
- De plaats van tafels, stoelen, bloembakken, wijnvaten en krijtbord. De tekst op het krijtbord is verzonnen.
- De namen en logo's van het biermerk op de luifels en het ronde uithangbord zijn weggelaten. Op het bord staat hier Café Krijnen.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI). Foto's van anderen zijn niet opgenomen.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/cafe-krijnen/) bij. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling). Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.

## 2.1.1

- Filter het Test Center op aandachtspunten en open de juiste koppeling vanuit een onbereikbare Hue Bridge of Govee-lamp.
- Zoek in Instellingen op ID of adres en controleer een gewijzigd LAN-adres voordat je opnieuw koppelt.

## 2.1.0

- Stel de wachttijd na de muziekstart in en laat kleur en helderheid geleidelijk wisselen tussen scènes van dezelfde groep. De tijdlijn houdt rekening met de duur van lampopdrachten.

## 2.0.9

- Centreer kamers op de plattegrond, stel hun positie in meters in en verschuif het 3D-beeld met muis, aanraking of toetsenbord.

## 2.0.8

- Voeg Sneeuwgolf en Kerstboomfinale als afzonderlijke stappen toe aan een opgeslagen show.

## 2.0.7

- Plan shows en kamerscènes eenmalig, dagelijks of jaarlijks met snelkeuzes voor de feestdagen.
- Speel Sneeuwgolf en Kerstboomfinale af in Mijn Huis.
- Voeg geselecteerde Matter-lampen en stopcontacten toe via Home Assistant en controleer verbindingen per kamer in het Test Center.

## 2.0.6

- Maak in de Showbouwer een kerstshow met eigen scènes. Bekijk Kerstgloed, Aftellen of Kamerfinale op de tijdlijn en pas de stappen aan voordat je opslaat.

## 2.0.5

- Refresh the light mixer with a horizontal master fader, colour-coded brand channels and scene details on desktop and mobile.
- Mijn Huis ondersteunt vierpuntskalibratie, wandindelingen importeren en exporteren, nauwkeurige plaatsing en tijdcorrectie per lamp. Bekijk kamers van boven en lijn wanden automatisch uit.
- Speel kleurverlopen en regenboogpatronen af over wanden en plafond. Controleer de stappen van een show op de tijdlijn en kopieer stappen.
- Houd de muziekklok aan tijdens het verzenden van opdrachten. Isoleer fouten van Hue Bridges en herken herhaald ontbrekende Govee LAN-antwoorden.
- Werk de 13 pakketten uit het voorstel voor 2.0.4 bij en voer de containercontrole zonder rootrechten uit.

## 2.0.3

- Upgrade zeroconf to address reported fixable vulnerabilities.
- Remove pip and ensurepip from the final runtime after dependency installation and tests.
- Require vulnerability checks at every severity before image publication.

## 2.0.2

- Download vooraf gebouwde en geteste AMD64- en ARM64-containers voor de stabiele app; geen lokale Docker-build meer.

## 2.0.1

- Voeg een JSON-export van lokale beveiligingscontroles toe via de gedeelde Security Center-kern.
- Behoud de bestaande ingress-beveiliging; CVE-details in de gedeelde export zijn nog niet beschikbaar.

## 2.0.0

- **Eén dashboard voor je verlichting.** Bedien Twinkly, Philips Hue en Govee vanuit Home. Maak kamers, groepen en scènes voor verschillende merken en gebruik de merkpagina’s voor functies van een specifieke lamp, Bridge of controller.
- **Mijn Huis.** Teken je plattegrond in 2D, plaats muren en lampen in 3D en koppel de ruimtes aan de kamers uit Home. Verplaats, draai en schaal lampen op de muur en bekijk hoe een lichtbeweging door de kamer loopt.
- **Lichtshows en muziek.** Bouw in Showbouwer een tijdlijn met scènes, kamers en een duur per stap. Voeg een soundtrack toe via Music Assistant en test de muziek apart. Gebruik de Google Home-handleiding om een opgeslagen show of kerstdemo met je stem te starten.
- **Merkfuncties en diagnose.** Gebruik Hue-zones, scènes en Entertainment, synchroniseer de Govee-cloudlijst en bedien ondersteunde Twinkly-groepen als één geheel. Test lampen in het Test Center en bekijk de netwerkkaart en releasecontroles in het Security Center.
- **Bediening op mobiel en desktop.** De pagina’s passen zich aan de schermbreedte aan. Muziekfuncties vereisen de bijbehorende Home Assistant-integratie of LedFX, afhankelijk van de gekozen functie.

## 0.1.45

- Beperk bestandstoegang voor GIF’s, effectafbeeldingen en productfoto’s tot hun eigen mappen.
- Schrijf tijdelijke bestanden volledig naar schijf voordat een afbeelding wordt vervangen.
- Haal de actuele Python-basis op voor de containertests en neem beschikbare Debian-beveiligingsupdates mee in de build.

## 0.1.44

- Beperk de toegang tot bestanden met GIF's, effecten en productafbeeldingen.
- Laad het Twinkly-logo lokaal en geef technische LedFX-foutdetails niet door aan de browser.
- Bouw op Debian Trixie, voer de app zonder rootrechten uit en controleer lokaal of de app reageert.

## 0.1.43

- Toon onbereikbare lampen als Offline en voeg een verwijderknop toe.
- Schrijf verbindingsfouten, herstel en verwijdering naar de Home Assistant-app-logboeken.

## 0.1.42

- Geef beide Home Assistant-appkaarten een eigen icoon en een korte beschrijving.
- Voeg een logo en introductie toe aan beide apppagina’s.

## 0.1.41

- Kies in Home Assistant tussen de stabiele app en een afzonderlijke bèta zodra die beschikbaar is.
- GitHub valideert beide installatievarianten en controleert de containerstart vóór publicatie.
- Werk de beschrijving en installatiehandleiding bij.

## 0.1.40

- Voeg tien LedFX-muziekstijlen toe, elk met een geanimeerd kerstboomvoorbeeld.

## 0.1.39

- Herstel de opstartfout van 0.1.38.
- Controleer Python-syntax, dashboard en geanimeerde muziek-GIF’s tijdens de Docker-build.

## 0.1.38

- Voorkom dat de browser na een update een oude Twinkly-interface blijft gebruiken.

## 0.1.37

- Kies uit zestien bewegende kerstboom-GIF’s in de muziekgalerij.
- Pas een muziekstijl met één klik toe en herken de actieve stijl aan de groene rand.

## 0.1.36

- Voeg zes LedFX-muziekstijlen toe aan de bediening en scènes.
- Bekijk en download een geanimeerd kerstboomvoorbeeld per muziekstijl.
- Neem live LedFX-frames op als kerstboom-GIF.

## 0.1.35

- Detecteer automatisch de broadcastadressen van actieve netwerkinterfaces.
- Controleer de lokale LedFX-API en Sendspin en toon installatie- en startinstructies.

## Wijzigingslogboek

## 0.1.34

- Bouw en speel lichtshows met livepatronen, GIF’s en muziekstappen.
- Stel per stap een groep, duur en helderheid in.
- Bewaar maximaal acht favorieten op de mengtafel.

## 0.1.33

- Meld definitieve lampfouten met UTC-tijd, lampnaam, IP en opdracht.
- Groepeer terugkerende fouten en laat automatische herstelpogingen geleidelijk minder vaak lopen.
- Vraag openbare apparaatinfo eerst zonder toegangstoken op.

## 0.1.32

- Toon de Matrix-GIF-galerij direct rechts onder het muziekkanaal.
- Voeg 50 nieuwe animaties toe in Ruimte, Tropisch, Retro, Pastel en Middernacht.

## 0.1.31

- Voeg 50 originele geanimeerde matrix-GIF’s toe met vierkante previews.
- Groepeer ze in vijf thema’s en bewaar de GIF-bestanden in een aparte map in de add-on.

## 0.1.30

- Voeg 50 ingebouwde livepatronen toe in vijf nieuwe categorieën.
- Gebruik dezelfde categorieën bij het maken van GIF’s.

## 0.1.29

- Herken ook GIPHY-afbeeldingslinks met een versietoken of met i.giphy.com.
- Probeer een extra kleine GIPHY-versie als de grotere versie niet past.

## 0.1.28

- Importeer gewone GIPHY-deellinks en directe GIPHY-afbeeldingslinks in de lokale GIF-bibliotheek.

## 0.1.27

- Verplaats de live-effectengalerij naar de mengtafel.
- Upload, maak, importeer en download GIF’s in een lokale bibliotheek.
- Speel GIF-kleuren rechtstreeks af op lampen of groepen.

## 0.1.26

- Voeg acht live patronen toe voor een lamp, groep of alle lampen zonder ze op de controllers op te slaan.

## 0.1.25

- Maak het tv-scherm compacter en voeg een live lichtmonitor met uitgangsniveau toe.
- Toon welke lampen op muziek staan en spring met één klik naar hun bediening.
- Voeg vijf snelkleuren toe voor alle lampen.

## 0.1.24

- Plaats Control Center in goud direct onder het Twinkly-logo en verwijder de losse kopteksten.

## 0.1.23

- Toon het volledige officiële Twinkly-logo in goud op een transparante achtergrond.
- Bewaar het SVG na de eerste download lokaal.

## 0.1.22

- Hernoem de app naar Twinkly Control Center.
- Voeg een lokaal, transparant Twinkly-beeldmerk toe aan het dashboard en het browsertabblad.

## 0.1.21

- Splits het mengpaneel in Bediening en Instellingen.
- Groepeer de lampbediening, scènepads en muziekbediening in een compactere responsieve indeling.
- Verplaats koppelingen, apparaatdetectie en groeps-, scène- en effectbeheer naar Instellingen.

## 0.1.20

- Gebruik dezelfde lokale hoesafbeelding als de Home Assistant-mediaspelerkaart.
- Geef bij automatische bronselectie voorrang aan een overeenkomende speler die een hoes meldt.

## 0.1.19

- Toon ook YouTube-miniaturen van de officiële afbeeldingsserver naast de lokale hoesafbeeldingen.
- Gebruik een beschikbare directe hoes als terugvaloptie als de lokale afbeelding faalt.
- Verwijder het automatisch laden van externe videobronnen.

## 0.1.18

- Kies de Home Assistant-mediaspeler rechtstreeks bij het tv-scherm.
- Bewaar de keuze centraal zonder herstart en bied automatische bronselectie aan.

## 0.1.17

- Maak van Nu speelt een tv-scherm met grotere hoesweergave.
- Gebruik de afbeelding van een overeenkomende Home Assistant-mediaspeler of een ingestelde speler.
- Toon videobediening als de speler een directe HTTPS MP4- of WebM-bron rapporteert.

## 0.1.16

- Toon de huidige Music Assistant-track in de mengtafel via LedFX Sendspin-metadata.
- Toon de albumhoes wanneer LedFX een lokale versie beschikbaar stelt.

## 0.1.15

- Voeg scènepads en eigen scènes per groep toe.
- Bewaar een centrale masterhelderheid voor muzieklicht.
- Toon muziekframes op de ledkaart en voeg stiltegedrag per groep toe.

## 0.1.14

- Bewaar de actieve muziekstijl centraal en toon die op alle browsers en na herstarts.
- Houd een nog niet toegepaste stijlkeuze apart van de actieve stijl.

## 0.1.13

- Vergroot de productfoto en verwijder de productlink en de toelichting onder de modelnaam.
- Bewaar opgehaalde productfoto’s lokaal tussen herstarts.

## 0.1.12

- Herken Twinkly Strings en Line op basis van de modelcode en toon bij ondersteunde reeksen een officiële referentiefoto.
- Lees bij bestaande apparaten de modelcode op de achtergrond uit.

## 0.1.11

- Verzend realtimeframes via één UDP-socket met een automatisch toegewezen bronpoort. Dit voorkomt een poortconflict wanneer meerdere Twinkly-lampen tegelijk op muziek reageren.

## 0.1.10

- Schermbrede, responsieve DJ-mengtafel met licht- en muziekbediening.
- Apparaatdiagnose met firmware, hardware, ledgegevens en wifi-informatie als de controller die meldt.

## 0.1.9

- Voeg Lichtloop, Muziekbanden, Blade Power+, Frequentiepuls en Muziekvuur toe.
- Bekijk de echte LedFX-frames als bewegende lichtbalk en neem een downloadbaar gifje op.

## 0.1.8

- Maak, bewerk en verwijder groepen en bedien de gekozen lampen tegelijk.
- Upload, vervang en verwijder eigen afbeeldingen bij lokale effecten.
- Groepen en afbeeldingen blijven bewaard in de appdata.

## 0.1.7

- Lees per controller de opgeslagen ledposities uit en toon die in een ledkaart.
- Draai 3D-kaarten en herken door de controller berekende layouts.
- Hergebruik ledposities twee minuten uit de cache.

## 0.1.6

- Speel het echte effect af op de lamp vanuit de effectkiezer.
- Bewaar herkenbare eigen namen per lamp en effect in je browser.
- Verwijder de illustratieve patronen die geen weergave van het echte effect waren.

## 0.1.5

- Kies een muziekstijl in het dashboard: Energiepuls, Kleurenspectrum, Bas en slag, Kleurgolf of Stroboscoop.
- Pas de stijl toe op alle lampen waarop Muziek is ingeschakeld.

## 0.1.4

- De knoppen Aan en Uit tonen per lamp de laatst gemeten status.
- De app schakelt de kleurmodus via de lokale Twinkly-API en toont meer details bij fouten.
- Lokale effecten hebben klikbare kaarten met illustratieve voorbeeldbeelden.

## 0.1.3

- Vernieuwd dashboard met Nederlands, Engels, Spaans en Duits.
- Aan probeert de laatst gebruikte lichtmodus te herstellen.
- Kleur gebruikt de lokale Twinkly-API.
- Opgeslagen films en ingebouwde effecten zijn per apparaat te laden.

## 0.1.2

- Koppel Music Assistant vanuit het Twinkly Kerst-dashboard.
- Configureer de Sendspin-bron en gedeelde DDP-uitgang in LedFX.

## 0.1.1

- Toon afgewezen opdrachten en netwerkfouten per apparaat.
- Ondersteun een instelbaar broadcastadres voor ontdekking.

## 0.1.0

- Eerste Home Assistant-app voor lokale bediening van RGB- en RGBW-Twinkly-verlichting.
- Zoek apparaten op het netwerk of voeg ze via IP toe.
- Bedien lampen afzonderlijk of tegelijk en stuur muziekeffecten van LedFX door.

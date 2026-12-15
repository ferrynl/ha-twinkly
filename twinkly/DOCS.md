# Christmas Control Center Beta voor Home Assistant

Bedien je Twinkly RGB- en RGBW-verlichting lokaal in Home Assistant. Groepeer lampen, bouw lichtshows met scènes en geanimeerde GIF's en laat de verlichting meebewegen met muziek via LedFX en Music Assistant. Het dashboard toont ook apparaatinfo, wifi-signaal en de ledkaart wanneer je controller die gegevens levert.

## Kies je versie in Home Assistant

| App in de Appwinkel | Geschikt voor |
| --- | --- |
| **Christmas Control Center** | Dagelijks gebruik met de stabiele versie. |
| **Christmas Control Center Beta** | Nieuwe functies eerder proberen. Verschijnt zodra er een bètarelease beschikbaar is. |

Beide staan in [Ferry’s Home Assistant-apps](https://github.com/ferrynl/ha-apps). De bèta heeft eigen appgegevens. Stop de stabiele app als je dezelfde lampen met de bèta test. Terug naar stabiel? Stop de bèta en start de stabiele app opnieuw. Voor de bèta gebruikt Home Assistant ingresspoort **18491** en gebruikt LedFX DDP-poort **18492**. De automatische LedFX-koppeling kiest zelf de DDP-poort.

## Installeren

1. Open in Home Assistant **Instellingen → Apps → Appwinkel → ⋮ → Repositories**.
2. Voeg `https://github.com/ferrynl/ha-apps` toe. Kies **Christmas Control Center Beta** voor de bèta of **Christmas Control Center** voor stabiel. Installeer en start de gekozen app.
3. Open de webinterface en kies **Zoeken op netwerk**. Broadcast werkt binnen hetzelfde subnet. Gebruik **IP toevoegen** bij gemiste apparaten en reserveer de adressen in DHCP.
4. Test aan/uit, kleur en dimmen per apparaat. **Aan** herstelt de laatst gebruikte modus als die bekend is. Anders probeert de app een warme vaste kleur en daarna alternatieve apparaatmodi. Gebruik **Kleur** voor een vaste RGB-kleur. Kies **Effecten laden** op een apparaatkaart om de opgeslagen Twinkly-films en ingebouwde effecten van dat apparaat te zien. Gebruik **Afspelen op lamp** om het echte effect te zien. Je kunt per lamp herkenbare namen bewaren in je browser. Cloud- en galerie-effecten zijn beschikbaar zodra de officiële app ze als lokaal effect naar de controller heeft geschreven.

## Offline lampen en logboeken

Een onbereikbare lamp krijgt **Offline** op de apparaatkaart. Christmas Control Center blijft de verbinding controleren. Met **Lamp verwijderen** haal je de offline lamp uit het dashboard. Voeg je dezelfde lamp later opnieuw toe via **Zoeken op netwerk** of **IP toevoegen**, dan komen de bestaande groepskoppelingen terug.

Open in Home Assistant **Instellingen → Apps → Christmas Control Center → Logboeken**. Daar staan verbindingsfouten met tijdstip, lampnaam, IP-adres, actie en technische oorzaak. Het logboek meldt ook wanneer een lamp weer online is of is verwijderd. Voor de bèta open je het logboek van **Christmas Control Center Beta**.

## Music Assistant en LedFx

Gebruik **LedFX controleren** in de muziekinstellingen. Twinkly vraagt lokaal `/api/info` op en controleert Sendspin. Bij een onbereikbare API kan de controle een gestopte installatie en een ontbrekende installatie niet onderscheiden. Open dan **LedFX installeren en starten** voor de stappen en de link naar de [LedFX-repository met Sendspin](https://github.com/Switch123456789/Home-Assistant-Apps).

Draait LedFX met Sendspin op dezelfde Home Assistant-host? Klik in Christmas Control Center op **Music Assistant koppelen**. De app zoekt de Sendspin-server, kiest die als actieve audiobron in LedFX en maakt zo nodig één DDP-uitgang met een starteffect aan. Voeg daarna **LedFx Twinkly** toe aan de afspeelgroep in Music Assistant. Onder **Muziekstijl** kies je een LedFX-effect voor de gedeelde uitgang. Kies **Stijl toepassen** om het effect te wisselen. De stappen hieronder zijn ook handmatig uitvoerbaar.

1. Installeer LedFx met Sendspin-ondersteuning die past bij je Music Assistant-versie. Zie de [Sendspin-handleiding van LedFx](https://docs.ledfx.app/en/latest/settings/sendspin.html).
2. Voeg in LedFx onder **Settings → Features** een Sendspin-server toe. Selecteer die onder **Settings → Audio**. Zet de LedFx-speler aan in Music Assistant en voeg hem toe aan een afspeelgroep met een compatibele speaker.
3. Maak in LedFx één **DDP**-apparaat met **120 pixels**, **RGB**, poort **18490** voor stabiel of **18492** voor bèta en als doel **127.0.0.1** als LedFx en Christmas Control Center dezelfde host-netwerkruimte gebruiken. Stel een audio-effect in op dat DDP-apparaat.
4. Draait LedFx op een andere host, stel dan als DDP-doel het LAN-IP van Home Assistant in. Zet in de configuratie van Christmas Control Center `ddp_source` op het IPv4-bronadres van LedFx zoals Home Assistant het ontvangt, en herstart de app.
5. Start muziek in Music Assistant en kies **Muziek** bij één lamp of bij **Alle lampen**. De status bovenaan toont of er DDP-frames binnenkomen. **Stop muziek** probeert de voorgaande modus te herstellen. Bij wegvallende frames gebeurt dit ook. Bij stilte kan LedFx zwarte frames blijven sturen.

DDP is UDP zonder authenticatie. Laat de poort binnen het lokale netwerk en gebruik een vertrouwde LedFx-bron. De webinterface loopt via Home Assistant Ingress. Gebruik bij voorkeur één app tegelijk om de modus van een lamp te wijzigen.

## Netwerk en caching

- Apparaatnaam, ledprofiel, pixelcount en IP-adres blijven in `/data/devices.json` bewaard. Een statusupdate van het webpaneel leest alleen de cache.
- Eén DDP-frame voedt alle lampen. Elke lamp houdt zijn eigen lokale sessie en een vooraf berekende pixelmapping. Alleen het nieuwste frame wordt bewaard.
- Standaard maximaal 20 frames per seconde per lamp, instelbaar van 5 tot 25. Een lokaal UDP-pakket gaat naar elke lamp of per fragment bij grotere apparaten. De realtime modus wordt ongeveer elke twee seconden gecontroleerd.
- Tot acht gelijktijdige apparaatoperaties. Bij een netwerkfout wacht de lamp vijf seconden voordat ze weer frames probeert te verwerken. De overige lampen houden hun eigen uitzendlus.
- Gedeelde animatie over maximaal 40 geregistreerde controllers, met 20 als beoogde opstelling. Praktische framerate hangt af van wifi, firmware en de lengte van de strings.

De app verdeelt hetzelfde effect over de ledvolgorde per controller. Via **Ledkaart laden** bekijk je de door de controller opgeslagen 2D- of 3D-ledposities. Een 3D-kaart kan worden gedraaid. De kaart is alleen-lezen. De groepen die je hier maakt, worden in Christmas Control Center opgeslagen.

## Als zoeken of bedienen niet werkt

De app probeert automatisch de broadcastadressen van actieve netwerkinterfaces en het ingestelde `discovery_broadcast` (standaard `255.255.255.255`). Laat die instelling normaal op de standaardwaarde staan. Gebruik vanuit de Home Assistant Terminal `curl -v --max-time 5 http://TWINKLY_IP/xled/v1/gestalt` en vervang TWINKLY_IP door het adres van de lamp. Als toevoegen lukt maar bedienen faalt, toont de webinterface de fout per apparaat.

## Groepen en effectafbeeldingen

Maak onder **Groepen** een groep met een naam en de gewenste lampen. Bedien aan/uit, kleur, helderheid en muziek voor die selectie, of pas de leden later aan.

Kies bij een effect **Afbeelding uploaden** en selecteer een JPG, PNG of WebP van maximaal 10 MB. De browser verkleint de afbeelding naar een stilstaand JPEG-voorbeeld. Groepen en voorbeelden blijven in de appdata staan en zijn zichtbaar op andere apparaten die dezelfde Home Assistant-installatie gebruiken.

## Muziekvoorbeeld

Kies een muziekstijl en klik **Stijl toepassen**. **Livevoorbeeld** toont de RGB-uitvoer van LedFX als lichtbalk. Met **Gifje opnemen** neem je drie seconden van de ontvangen frames op. Het voorbeeld verschijnt in het dashboard en kan worden gedownload. Beide functies hebben actieve LedFX-frames nodig en kunnen ook worden gebruikt voordat je Muziek op een Twinkly-lamp inschakelt.

## Apparaatinfo

Klik op **Apparaatinfo laden** bij een lamp. De app leest model, firmware, ledgegevens, netwerkstatus en RSSI uit voor zover de controller die rapporteert. De diagnose wordt één minuut gecachet. Ontbrekende wifi-velden krijgen geen geschatte waarde.

Modelkaarten gebruiken de productcode uit de Twinkly-API. Voor bekende Strings RGB+W- en Line-codes toont de kaart een officiële foto van de productreeks, bij het eerste gebruik opgehaald vanaf Twinkly en daarna uit de lokale appdata geladen. Een reeksfoto kan een andere uitvoering tonen. Onbekende codes krijgen alleen hun modelcode.

De actieve muziekstijl wordt na een geslaagde LedFX-koppeling of stijlwijziging centraal bewaard. Andere browsers tonen deze stijl automatisch. Na een update vanaf een oudere versie verschijnt de status zodra je een stijl toepast of Music Assistant opnieuw koppelt.

## Scènes, masterfader en stilte

De scènepads bevatten Kerst rustig, Trance en Alles uit. Sla ook eigen scènes op met de gekozen groep, muziekstijl en masterstand. De master regelt de helderheid van alle muziekframes. Klik op Toepassen om een gewijzigde stand op te slaan. Een geopende ledkaart toont muziekframes op de gemeten ledposities.

Kies in de groepsinstellingen wat er gebeurt bij wegvallende of enkele seconden volledig zwarte LedFX-frames: vorige modus, warm wit of uitfaden. Bij overlappende groepen wint de eerste ingestelde afwijkende regel. Als LedFX tijdens stilte gekleurde frames blijft sturen, kan de app de stilte niet herkennen.

Het **Nu speelt**-scherm toont titel, artiest en album uit de Sendspin-metadata die LedFX ontvangt. De hoes verschijnt wanneer LedFX een lokale hoes heeft opgeslagen. De weergave werkt met LedFX op dezelfde host en vereist dat Music Assistant trackgegevens naar de gekoppelde speler stuurt.

Het tv-scherm kan ook de afbeelding uit Home Assistant tonen. De app zoekt een actieve speler met dezelfde titel als LedFX. Stel bij **Configuratie** desgewenst `media_player` in op de exacte entiteit, bijvoorbeeld `media_player.woonkamer`. Het scherm toont lokale hoezen en ondersteunde YouTube-miniaturen.

Gebruik **Tv-bron** bij het scherm om rechtstreeks een Home Assistant-mediaspeler te kiezen. **Automatisch** blijft de optie om de track op basis van LedFX te koppelen. De keuze wordt centraal bewaard. De instelling `media_player` dient als beginwaarde zolang je nog geen keuze in het mengpaneel hebt opgeslagen.

Op de pagina **Twinkly** vind je het mengpaneel met licht, muziek, tv, scènepads en Twinkly-groepen. Het **Test Center** bevat de Twinkly-ledmapping en tests voor Philips Hue en Govee. Het **Security Center** bevat de netwerkkaart met Twinkly-apparaten, Hue Bridges en de lampen per Bridge. In **Instellingen** beheer je verbindingen, taal, Music Assistant, de tv-bron, Twinkly-groepen, scènes en effectafbeeldingen.

Het Twinkly-beeldmerk is lokaal opgenomen als transparant SVG, gebaseerd op [Simple Icons](https://github.com/simple-icons/simple-icons/blob/develop/icons/twinkly.svg). Het merk is van Twinkly.

De kop gebruikt het volledige [officiële Twinkly-logo](https://twinkly.com/cdn/shop/files/Twinkly_Logo_White.svg) met een gouden kleurverloop. De add-on haalt het SVG bij de eerste weergave op en bewaart het in de lokale appdata. Het bestaande kleine beeldmerk blijft het icoon van het browsertabblad.

De **Live effectengalerij** streamt 58 eigen patronen naar één lamp, een groep of alle lampen. Ze gebruiken geen opslagplaats op de controller. Kies **Stop live-effect** om de vorige lampmodus te herstellen.

De mengtafel bevat een GIF-bibliotheek. Upload een GIF, maak een GIF uit een live patroon of importeer een rechtstreekse HTTPS-URL als die site browserdownloads via CORS toestaat. De bibliotheek bewaart maximaal 30 GIF’s van elk maximaal 512 KiB en 120 frames. De app vertaalt de GIF-kleuren naar één rij voor de leds. Je kunt het origineel weer downloaden.

Bij **Importeer URL** kun je ook een gewone GIPHY-deellink plakken. De add-on haalt een geschikte GIF-versie op bij GIPHY en slaat die lokaal op.

Onder **Matrix-GIF’s** staan 100 originele geanimeerde vierkanten in tien thema’s, rechts in de mengtafel. De GIF-bestanden worden tijdens het bouwen lokaal in de afzonderlijke map `matrix_gifs` gemaakt. Voor een ledstreng zet de app de 12 bij 10 pixels rij voor rij om naar de ledvolgorde.

Met **Showbouwer** maak je een reeks van maximaal 30 stappen met een patroon, lampgroep, duur en helderheid per stap. Muziekstappen gebruiken de huidige LedFX-stijl. De add-on speelt de show af en herstelt de vorige lampmodus bij het einde van elke stap. **Favorieten** biedt maximaal acht snelkeuzes voor de huidige doelkeuze van de effectengalerij.

## Philips Hue en Govee

Je koppelt Philips Hue en Govee via **Instellingen → Verbindingen**. Controleer voor Hue de SHA256-vingerafdruk via een vertrouwde bron en druk vlak voor het koppelen op de fysieke Bridge-knop. Activeer voor Govee eerst LAN-bediening in de Govee-app.

Op **Philips Hue** zie je de kamers en zones die op elke gekoppelde Bridge staan. Zet een kamer of zone aan of uit en pas de helderheid aan als de Bridge die functie meldt. De opgeslagen Hue-scènes staan bij de kamer of zone. Klik op een scène om die op de Bridge te activeren. Met **Afbeelding kiezen** bewaar je een JPG, PNG of WebP lokaal als eigen scènevoorbeeld. Na verwijderen verschijnt de standaardpreview weer.

Onderaan de app opent het versienummer de bijbehorende changelog. De roadmap ernaast beschrijft de verbeteringen voor 2.x en de geplande kerstrelease 3.0.

**Home** toont de lampen van alle drie merken. In een gemengde groep kun je aan/uit, helderheid en kleur bedienen voor lampen die die functie aanbieden. Het resultaat vermeldt afzonderlijk welke lampen de opdracht hebben aangenomen, welke zijn overgeslagen of mislukt en welke Govee-opdrachten onbevestigd zijn. De bestaande Twinkly-groepen blijven beschikbaar voor effecten, lichtshows, muziek en LED-mapping.

Gebruik bij actieve LedFX-muziek op Home de **Masterfader muziek** voor de gemengde groep. Twinkly past de pixelframes aan. Hue en Govee dimmen relatief ten opzichte van de helderheid bij de start als die bekend is en herstellen die bij stoppen.

De app toont Govee-bediening zodra een lokaal statusbericht de benodigde functies aangeeft. Bij een geldige gemelde wittemperatuur verschijnt ook de wittemperatuurregelaar. Govee bevestigt de uitvoering van opdrachten niet. De directe bediening gebruikt je lokale netwerk.

Voor Govee-scènes en segmenten kun je optioneel de officiële cloudkoppeling gebruiken. Vraag in Govee Home een API-sleutel aan. De handleiding onder **Govee → Govee-cloud** toont waar je in Home Assistant bij **Configuratie** de ongebruikte optionele opties zichtbaar maakt en `govee_api_key` invult. Sla op en herstart de app. Open **Govee → Govee-cloud → Cloudlampen ophalen**. Kies een lamp om de functies voor dat model te zien. De lijst kan ook lampen bevatten die niet via LAN zijn gekoppeld.

## Kerstdemo starten met Google Home

Maak in Home Assistant een script **Kerstdemo**. Kies **Bewerken in YAML** en plak:

```yaml
alias: Kerstdemo
mode: single
sequence:
  - event: christmas_control_center_demo
    event_data:
      room: Woonkamer
```

Gebruik bij `room` exact de kamernaam uit Christmas Control Center. Start het script één keer in Home Assistant om de kamer te controleren. Deel het script daarna via je Home Assistant-koppeling met Google Assistant. Maak in Google Home een routine met de gesproken starter **start de kerstdemo** en kies als actie het script **Kerstdemo** (een scène in Google Home).

De show draait in de add-on en gebruikt de gekoppelde Twinkly-groepen en beschikbare kleurverlichting in de gekozen kamer. De initiële blackout en beide veegbewegingen wijzigen de lampen in die kamer. Het logboek toont wanneer een verkeerde kamernaam of een al actieve show de start verhindert.

Open **Google Home** in het menu voor een kopieerbaar script. Kies **Eigen opgeslagen show** om een show uit Show Studio met een eigen gesproken starter te starten.

## Mijn Huis en Showbouwer in 2.0.5

1. Geef een wand een breedte en hoogte. Kies een foto en gebruik **Foto rechtzetten** vóór het plaatsen van lampen. Wijs linksboven, rechtsboven, rechtsonder en linksonder aan. Na opslaan vervangt de uitsnede de foto. Bewaar het origineel zelf. De app bewaart een kleine JPEG zonder EXIF op de eigen installatie.
2. Sleep lampen naar de wand. Selecteer een lamp en stel X en Y in procenten, de hoek en de tijdcorrectie in. Een correctie van 100 ms laat de app een trage lamp 100 ms eerder aansturen ten opzichte van de andere lampen. Test de werkelijke reactie op locatie.
3. **Wandindeling** exporteert een JSON-bestand met versie 1, afmetingen, apparaat-ID’s, beschikbare model- en firmwaregegevens en posities. De foto, inloggegevens en individuele LED-kaarten blijven buiten de export. Importeren vervangt de plaatsingen op de geselecteerde wand. Controleer of de apparaat-ID’s overeenkomen.
4. Gebruik de 3D-weergave om vloer- en plafondlampen te plaatsen. Bovenaanzicht en automatisch uitlijnen wijzigen de opgeslagen vrije wandposities niet. De kamereffecten gebruiken de opgeslagen posities. Plaats elke lamp maar één keer per kamer. Bij duplicaten gaat de eerste wand voor.
5. Met **Hele kamer inclusief plafond en vloer** lopen effecten ook van voor naar achter. Controleer de volgorde vóór het afspelen. Alleen ingeschakelde, bereikbare RGB-lampen en geschikte groepsleden doen mee. Bij ruimtelijke effecten is een lamp of groep één kleurpunt. De Twinkly-kaart toont de LED-indeling waar die beschikbaar is.
6. In de Showbouwer spring je via de tijdlijn direct naar een stap. Kopieer een stap voor herhaling, kies de kamer en scène en stel de duur in. De tijden zijn geplande startmomenten. Music Assistant en de lampen kunnen een eigen vertraging hebben.

### Verbindingen testen

- **Hue** gebruikt de lokale Bridge. Controleer de certificaatvingerafdruk, koppel met de fysieke knop en test per Bridge een lamp. Voor realtime muziek is een geschikte Entertainment-ruimte nodig.
- **Govee LAN** toont alleen bediening die het apparaat via een statusantwoord meldt. Drie opeenvolgende onbeantwoorde controles geven ‘Niet bereikbaar’. Een nieuw antwoord herstelt de status. Een verzonden UDP-opdracht blijft onbevestigd.
- **Govee Cloud** is optioneel. Scènes en segmenten hangen af van de door het model gemelde mogelijkheden. De app streamt geen muziek via de cloud. Controleer per model de LAN-bediening en test het herstel van de oude toestand na een lichttest.

## Kerstshows maken

Open **Showbouwer**, kies de groep en klap **Kerstshows** open. De voorbeelden gebruiken je eigen scènes uit Home. Je kunt de kleuren, helderheid en aan/uit-stand dus vooraf in Home bepalen.

- **Kerstgloed** wisselt twee scènes af in vijf stappen van samen 80 seconden. Kies bijvoorbeeld warm wit en zacht goud.
- **Aftellen** wisselt tien seconden lang elke seconde van scène en eindigt met vijf seconden scène A.
- **Kamerfinale** start elke twee seconden een scène in de volgende kamer. De laatste stap duurt acht seconden. Kies per kamer een scène of kies ‘–’ om die kamer over te slaan. Je hebt twee tot twintig kamers met scènes nodig.

Bekijk de tijdlijn en kies **Gebruik als nieuwe show**. Een bestaand concept wordt alleen na bevestiging vervangen. Pas daarna de volgorde, duur en muziek aan en kies **Opslaan**. Alleen **Afspelen** start de show.

## Feestdagen en planning

Open **Showbouwer → Feestdagen en planning** en kies een opgeslagen show of een scène uit een kamer. Kies een datum, tijd en herhaling. De snelkeuzes voor 24, 25 en 31 december stellen een jaarlijkse herhaling in. Plan bijvoorbeeld de scène Kerstlicht om 18.00 uur en een aparte dimscène voor dezelfde kamer om 22.00 uur.

De add-on bewaart de tijdzone van je browser. Controleer die als je op reis bent. De browser mag dicht, de add-on moet tijdens de gekozen minuut draaien. Gemiste momenten worden overgeslagen, ook bij het ingaan van de zomertijd. Bij de overgang naar wintertijd start dezelfde planning maximaal één keer per dag. Tijdens een lopende show wordt een startmoment overgeslagen. In de kalender zie je de laatste startpoging. Controleer na wijzigingen aan een groep of de juiste apparaten nog meedoen.

## Wintereffecten in Mijn Huis

Plaats ingeschakelde kleurenlampen op de wand en bekijk de volgorde met **Sneeuwgolf**. Kies de hele kamer om ook het plafond en de vloer mee te nemen. Plaats een kerstboom in die kamer om **Kerstboomfinale** te kiezen. De dichtstbijzijnde lamp bij de piek begint. Koppel de kamer aan een groep in Mijn Huis. In de Showbouwer kies je daarna bij een stap de kamer, het effect en de duur. Alleen ingeschakelde kleurenlampen uit die groep met een positie in de kamer doen mee. Zet ze eventueel aan met een voorafgaande scène.

## Matter via Home Assistant

Koppel je apparaten eerst via de Matter-integratie van Home Assistant. Vul in de configuratie van de add-on bij `matter_entities` de gewenste entiteiten in, bijvoorbeeld `light.kerstboom,switch.kerstster`. Sla op en herstart de add-on. Laat het veld leeg om Matter uit te schakelen. Controleer de bereikbaarheid per kamer in het Test Center.

Alleen geselecteerde Matter-entiteiten van het type light en switch worden aangestuurd. Dimmen en kleur hangen af van de mogelijkheden van de lamp. Een verzonden opdracht bevestigt geen fysieke verandering. Matter doet niet mee met live muzieksynchronisatie. **Alle lampen** slaat schakelaars over. Een schakelaar in een groep volgt wel de aan- en uitopdrachten van die groep, inclusief scènes en geplande shows. Selecteer alleen decoratie die veilig automatisch kan schakelen.

## Grote plattegronden

Kies bij meerdere kamers in de 2D-plattegrond een kamer om deze te centreren. Stel X en Z in meters in en kies **Opslaan**. Met de pijltjestoetsen op een kamertegel verplaats je die kamer 25 cm per keer. Houd Shift ingedrukt voor 5 cm. In 3D verschuift **Beeld verschuiven** alleen het zicht op je huis. Sleep of gebruik de pijltjestoetsen. **Beginstand** herstelt het oorspronkelijke beeld.

## Muziek en scèneovergangen

Kies in de Showbouwer onder **Scèneovergang** voor direct wisselen of een overgang van 0,5, 1 of 2 seconden. Bij twee opeenvolgende ingeschakelde scènes in dezelfde groep verandert de app de helderheid en kleur stapsgewijs als beide scènes die waarden bevatten. Bij een andere kamer, een uitgeschakelde scène of een wintereffect wisselt de show direct. De overgang valt binnen de tijd van de nieuwe stap en eindigt uiterlijk een kwart seconde voor het geplande einde, voor zover de apparatuur op tijd reageert.

Hoor je de muziek pas nadat het licht al verandert? Kies je Music Assistant-speler en vul bij **Wachttijd na muziekstart** bijvoorbeeld 750 ms in. De eerste stap wacht dan 0,75 seconde na het antwoord van Music Assistant. Je kunt 0 tot 10.000 ms instellen. Dit is een vaste correctie per show. De app meet het geluid van je luidspreker niet. Bij een mislukte muziekstart begint de lichtshow meteen.

## Verbindingen controleren en herstellen

Open **Test Center → Verbindingen per merk en kamer** en kies **Alleen aandachtspunten**. Controleer eerst de voeding en het netwerk en kies daarna **Opnieuw controleren**. Een ontvangen Govee LAN-status betekent dat de lamp antwoordde. Of een specifieke opdracht is uitgevoerd, moet je apart controleren.

- **Hue** — Als de Bridge bereikbaar is en één lamp ontbreekt, controleer die lamp in de Hue-app. Als de hele Bridge ontbreekt, controleer dan ook de netwerkkabel. Een onbereikbare Bridge blijft zichtbaar als er nog geen lampen zijn ingelezen.
- **Govee** — Controleer of LAN-bediening aanstaat in Govee Home.
- **Twinkly** — Controleer wifi en voeding en zoek de lamp opnieuw.
- **Matter** — Controleer de entiteit in Home Assistant en de instelling `matter_entities`.
- **Ontbrekend kamerlid** — Controleer in Home welke lampen aan de kamer zijn toegewezen. Herstel eerst de verbinding voordat je de groep wijzigt.

### Gewijzigd adres van een Hue Bridge of Govee-apparaat

1. Kies **Verbinding herstellen** bij de juiste ID. Je kunt ook in **Instellingen → Verbindingen** op ID of adres zoeken en **Opnieuw koppelen** kiezen.
2. Kies **Zoek dit apparaat**. Alleen gevonden adressen voor die ID verschijnen. Controleer het adres ook in je router of de app van de fabrikant. Een overeenkomende ID bewijst de identiteit van het apparaat niet.
3. Selecteer het juiste adres. Controleer bij Hue opnieuw de certificaatvingerafdruk via een vertrouwde bron en volg de koppelstappen. Bevestig alleen als de gegevens kloppen.
4. Kies **Opnieuw koppelen** in het formulier om de verbinding op te slaan. Controleer daarna de status in het Test Center. Bij een mislukte zoekactie blijft de bestaande koppeling behouden.

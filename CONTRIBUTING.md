# Testen en releases

Voeg voor elke nieuwe of gewijzigde functie een regressietest toe. Werk bestaande tests bij als het verwachte gedrag verandert. Voeg API- en dashboardtests toe in `twinkly/test_dashboard.py` of een nieuw `test_*.py`-bestand in dezelfde map. Zet tests voor releases en installatiemetadata in `scripts/test_*.py`.

- `docker build twinkly` voert de Python- en dashboardtests uit.
- `python -m unittest discover -s scripts -v` test de installatievarianten. Installeer vooraf `PyYAML==6.0.2`.
- GitHub Actions bouwt en start beide varianten op amd64 en arm64 en controleert de muziek-GIF’s en het dashboard.

Verhoog `version` in `twinkly/config.yaml` en voeg een bijbehorende sectie toe bovenaan `twinkly/CHANGELOG.md`. Open na het samenvoegen **Actions → Twinkly-tests en release → Run workflow** op `main`. Kies `beta` plus een uniek oplopend bètanummer voor die versie, of `stable`. De workflow publiceert de geteste commit pas na beide architectuurchecks. Maak releases via deze workflow. De centrale appwinkel haalt de releases op en gebruikt voor de bèta een aparte appmap.

## Acceptatie van de verlichting en de editor

De browsertests gebruiken gesimuleerde apparaten. Start vanuit de projectmap de statische testserver met `python -m http.server 8765 --bind 127.0.0.1 --directory twinkly`. Draai in een tweede terminal met Playwright Test 1.56.1 en Chromium de opdracht `npx playwright test twinkly/studio.spec.cjs --workers=1`. Met `TWINKLY_TEST_CHROME` kun je het pad naar Chromium opgeven. Draai daarnaast `node --test twinkly/test_network_map.cjs`. De losse mixercontrole gebruikt Python Playwright en Chromium via `python scripts/check_mixer.py`.

Leg voor een fysieke acceptatietest de appversie, het model, de firmware en het resultaat per stap vast. Laat netwerkadressen en sleutels weg.

1. Test Hue met twee Bridges. Onderbreek de verbinding met één Bridge en controleer of de andere bedienbaar blijft. Start en stop Entertainment en vergelijk helderheid, kleur en aan/uit met de beginsituatie.
2. Test Govee eerst zonder cloudsleutel. Controleer het herstel na drie gemiste LAN-antwoorden. Controleer bij optionele cloudsynchronisatie welke segmenten het model meldt en of alleen de gekozen segmenten reageren.
3. Test een Twinkly-groep naast Hue en Govee. Controleer in Mijn Huis de looprichting over twee aansluitende muren, vloer en plafond. Vergelijk met de voorbeeldvolgorde en corrigeer de timing per lamp.
4. Speel een show met Music Assistant en meerdere kamers af. Vergelijk begin en einde met de geplande tijden. Stop vanaf een tweede browser en controleer dat ook de muziek stopt.

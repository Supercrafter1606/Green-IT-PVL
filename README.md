# HfT Stuttgart User Journey

Für die PVL soll eine User Journey auf der Website der HfT Stuttgart mit dem Green Metrics Tool (GMT) gemessen werden.
Hierfür wird [Playwright](https://playwright.dev/) genutzt, welches einen Browser im Headless-Modus startet und die Interaktionen auf der Website ausführt.

Für die Messung darf die GitHub Codespaces-Umgebung genutzt werden, die in der Vorlesung eingeführt wurde. Erklärungen zur Nutzung von GitHub Codespaces siehe Folien "GIT-Messungen_und_Monitoring_2_Uebungen.pdf" in Moodle.

Bitte beachten: Für echte Energiemessungen ist GitHub Codespaces ungeeignet und dient hier nur zu Lernzwecken! Für echte Energiemessungen kann bspw. die SaaS-Version von GMT genutzt werden: [https://metrics.green-coding.io/request.html](https://metrics.green-coding.io/request.html)

## Aufgabenstellung

Die Aufgabe darf in **Gruppenarbeit** durchgeführt werden.

Maximale Gruppengröße: 3 Personen

In der Datei [playwright-flow.py](./playwright-flow.py) finden Sie ein Playwright-Skript mit unvollständigem User Journey. Es enthält mehrere Todos. Vervollständigen Sie zunächst die User Journey und führen sie anschließend eine Messung mit dem GMT durch, wie unten beschrieben.

Playwright ist sehr mächtig. Für dieses simple Nutzungsszenario benötigen wir jedoch nur ein paar wenige Befehle. Die für uns relevanten Befehle finden Sie auf den folgenden Doku-Seiten:
- [Actions](https://playwright.dev/python/docs/input)
- [Pages](https://playwright.dev/python/docs/pages)
- [Locators](https://playwright.dev/python/docs/locators)

### Abgabe

Bitte Deadline in Moodle beachten!

Als ZIP in Moodle hochladen:

- Fertiges Skript "playwright-flow.py"
- Screenshot CPU Auslastung Ausschnitt "User Journey"
- Screenshot Machine Energy Ausschnitt "User Journey"
- Text-Datei mit Namen der Beteiligen

Die Graphen für die 2 Screenshots werden angezeigt, nach einem Klick auf "Fetch time series". Bitte entsprechend den Zoom so ausrichten, dass nur der tatsächliche "User Journey" im Screenshot zu sehen ist.

Die Screenshots sollten in etwa wie die hier verlinkten aussehen:
- [CPU](./images/cpu.png)
- [Energy](./images/energy.png)

## Vorbereitung

1. Starten der GitHub Codespaces-Umgebung: <https://github.com/envite-consulting/green-metrics-tool/tree/green-it-lecture>
2. Ausführung der Befehle in "Einrichtung" oder, falls die Codespaces-Umgebung aus der Übung wiederverwendet wird, beachten Sie bitte die Hinweise im Abschnitt "Neustart Codespaces-Umgebung" ([green-it-lecture.md](https://github.com/envite-consulting/green-metrics-tool/blob/green-it-lecture/.devcontainer/green-it-lecture.md))
3. Klonen dieses Repositories:
    ```sh
    git clone https://gitlab.com/envite-consulting/gswe-lecture-public/pvl-measurement.git
    cd pvl-measurement
    ```

## Playwright

Für die Entwicklung vom Playwright-Skript ist es hilfreich, dieses zunächst direkt auszuführen (ohne Docker und ohne GMT).

### Installation

Wenn Sie sich in der GitHub Codespaces mit GMT befinden, können Sie die virtuelle Python-Umgebung (venv) für die Abhängigkeiten von Playwright mitnutzen.
Falls Sie sich in einer separaten Umgebung befinden, legen Sie sie sich eine neue venv an (`python -m venv venv`).

```bash
# Virtuelle Python-Umgebung aktivieren
source venv/bin/activate

# Playwright und Chromium installieren
pip install playwright
playwright install-deps
playwright install chromium
```

### Ausführung

Ausführung headless und ohne Caching:

```bash
# Virtuelle Python-Umgebung aktivieren (falls noch nicht geschehen)
source venv/bin/activate

# Skript ausführen
python playwright-flow.py
```

### Ausführung mit Proxy Server (optional)

Mithilfe eines Reverse Proxies lassen sich die Interaktionen auf der Website isoliert vom Netzwerk testen.
Hierfür wird das Nutzungsszenario zweimal ausgeführt. Bei der ersten Ausführung speichert der Reverse Proxy alle Netzwerkzugriffe. Bei der zweiten Ausführung agiert der Reverse Proxy als Cache, so dass die Ressourcen direkt geladen werden, ohne erneuten Zugriff auf den Server der HfT.

```bash
# Virtuelle Python-Umgebung aktivieren (falls noch nicht geschehen)
source venv/bin/activate

# Reverse Proxy starten
docker compose up squid -d

# Skript mit Proxy-Server ausführen
PROXY_SERVER=http://localhost:3128 python playwright-flow.py
```

Reverse Proxy beenden:

```sh
docker compose down
```

### Ausführung mit UI (optional)

Zum Debugging ist es hilfreich, den Browser im Headful- anstatt Headless-Modus zu starten.

```sh
HEADLESS=false python playwright-flow.py
```

**Hinweis:**
Innerhalb von GitHub Codespaces funktioniert dies nicht, da kein XServer zur Verfügung steht!

---

## Ausführung mit GMT

Wenn das Playwright-Skript funktioniert, kann nun die abschließende Energiemessung mit dem GMT durchgeführt werden.
Wechseln Sie hierfür in das Verzeichnis, in dem sich das `runner.py` Skript von GMT befindet:

```sh
cd /workspaces/green-metrics-tool/
```

GMT starten:

```sh
docker compose -f docker/compose.yml up -d
```

Virtuelle Python-Umgebung starten:

```sh
source venv/bin/activate
```

Schnelle Ausführung (zum Testen, ob das Szenario funktioniert):

```sh
python3 runner.py --name "HfT Stuttgart User Journey (quick)" --uri "/workspaces/green-metrics-tool/pvl-measurement" --filename "usage_scenario_without_warmup.yml" --skip-system-checks --skip-unsafe --dev-no-sleeps --dev-cache-build --dev-no-optimizations
```

Reguläre Ausführung:

```sh
python3 runner.py --name "HfT Stuttgart User Journey" --uri "/workspaces/green-metrics-tool/pvl-measurement" --skip-system-checks --skip-unsafe --measurement-baseline-duration=5 --measurement-idle-duration=5
```

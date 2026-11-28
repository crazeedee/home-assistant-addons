# Argon ONE OLED Display

Zeigt Systeminfos im Wechsel auf dem 128×64-OLED des Argon ONE V5. Alle Einstellungen findest du im Reiter **Konfiguration**.

## Anzeigen

Unter **Anzeigen** schaltest du jede Anzeige einzeln an oder aus. Die eingeschalteten Anzeigen laufen in dieser Reihenfolge durch. Die Bilder zeigen Beispielwerte.

| Schalter | Vorschau | Inhalt |
|---|---|---|
| **HA-Status** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/hastatus.png" alt="HA-Status" width="128" height="64"> | Verfügbare Updates und Datum des letzten Backups |
| **Uhr** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/clock.png" alt="Uhr" width="128" height="64"> | Datum und Uhrzeit |
| **CPU** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/cpu.png" alt="CPU" width="128" height="64"> | Auslastung und Temperatur |
| **Speicherplatz** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/storage.png" alt="Speicherplatz" width="128" height="64"> | Belegter und gesamter Speicherplatz |
| **Arbeitsspeicher** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/ram.png" alt="Arbeitsspeicher" width="128" height="64"> | Belegter und gesamter RAM |
| **Temperatur** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/temp.png" alt="Temperatur" width="128" height="64"> | CPU-Temperatur mit Status Normal, Warm oder Heiß |
| **Lüfter** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/fan.png" alt="Lüfter" width="128" height="64"> | Drehzahl und Leistung des Pi-5-Lüfters (standardmäßig aus) |
| **Netzwerk** | <img src="https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/ip.png" alt="Netzwerk" width="128" height="64"> | IP-Adresse und Verbindungsstatus |

Sind alle Anzeigen aus, zeigt das Display die Uhr.

## Weitere Einstellungen

| Einstellung | Bedeutung | Standard |
|---|---|---|
| **Temperatureinheit** | `C` oder `F` | `C` |
| **Sekunden pro Anzeige** | Wie lange jede Anzeige stehen bleibt (5 bis 300) | `30` |
| **Display-Drehung** | `180`, wenn das Gehäuse auf dem Kopf eingebaut ist | `0` |
| **Debug-Logging** | Ausführliche Logs zur Fehlersuche | aus |

## Taster am Gehäuse

| Aktion | Wirkung |
|---|---|
| Einmal drücken | Nächste Anzeige |
| Zweimal drücken | Vorherige Anzeige |
| 6 Sekunden halten | Erste Anzeige |
| 10 Sekunden halten | Neustart (mit 5 Sekunden Countdown zum Abbrechen) |
| 15 Sekunden halten | Herunterfahren (mit 5 Sekunden Countdown zum Abbrechen) |

## Probleme

- **Display bleibt dunkel:** I2C muss auf dem Raspberry Pi aktiviert sein. Das Log des Add-ons zeigt, welche I2C-Geräte gefunden wurden.
- **Lüfter zeigt „No Tach Signal“:** Der Lüfter liefert keine Drehzahl. Schalte die Anzeige dann aus.
- Mehr Details stehen im [README](https://github.com/crazeedee/home-assistant-addons/tree/main/argon-oled-addon).

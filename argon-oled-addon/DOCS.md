# Argon ONE OLED Display

Zeigt Systeminfos im Wechsel auf dem 128×64-OLED des Argon ONE V5. Alle Einstellungen findest du im Reiter **Konfiguration**.

## Anzeigen

Unter **Anzeigen** schaltest du jede Anzeige einzeln an oder aus. Die eingeschalteten Anzeigen laufen in dieser Reihenfolge durch. Die Bilder zeigen Beispielwerte.

| Schalter | Vorschau | Inhalt |
|---|---|---|
| **HA-Status** | ![HA-Status](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/hastatus.png) | Verfügbare Updates und Datum des letzten Backups |
| **Uhr** | ![Uhr](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/clock.png) | Datum und Uhrzeit |
| **CPU** | ![CPU](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/cpu.png) | Auslastung und Temperatur |
| **Speicherplatz** | ![Speicherplatz](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/storage.png) | Belegter und gesamter Speicherplatz |
| **Arbeitsspeicher** | ![Arbeitsspeicher](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/ram.png) | Belegter und gesamter RAM |
| **Temperatur** | ![Temperatur](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/temp.png) | CPU-Temperatur mit Status Normal, Warm oder Heiß |
| **Lüfter** | ![Lüfter](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/fan.png) | Drehzahl und Leistung des Pi-5-Lüfters (standardmäßig aus) |
| **Netzwerk** | ![Netzwerk](https://raw.githubusercontent.com/crazeedee/home-assistant-addons/main/argon-oled-addon/images/screens/ip.png) | IP-Adresse und Verbindungsstatus |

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

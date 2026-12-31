# Musik-Universal-Prompt-Ersteller · Systeme

Wähle die Variante für dein System. Für die Installation genügt das jeweilige Paket.

| System | Inhalt | Einstieg |
|---|---|---|
| [ChatGPT / Codex](chatgpt/) | 1 Skill | [Plugin-Ordner](chatgpt/) |
| [Google Antigravity](antigravity/) | 1 Skill | [Anleitung](antigravity/README.md) |
| [Claude](claude/) | 1 Skill | [Konto oder lokale Installation](claude/README.md) |
| [Meta / Muse](meta/) | 1 Skill | [Custom Skill](meta/README.md) |

[Zur Projektübersicht](../README.md)

Alle Varianten arbeiten mit demselben musikalischen Fachstand. Die Anbieter von Musik-KIs sind Ausgabemöglichkeiten des Prompts. Die Plugins erzeugen kein Audio.

## Pflege

Die gemeinsame Quelle ist [skills/musikprompt](../skills/musikprompt/). Änderungen dort und an der Hauptlizenz vornehmen. Die Version stammt aus dem Hauptmanifest. Beim Versionswechsel auch das Codex-Manifest und die Angaben in den Haupt-READMEs aktualisieren.

Vom Projektstamm aus mit Python 3.9 oder neuer:

1. `python3 tools/sync.py --write` aktualisiert die Kopien.
2. `python3 tools/sync.py` prüft ohne Schreibzugriff auf Abweichungen.
3. `python3 tools/sync.py --zip ../pakete` erstellt vier separate ZIP-Dateien.

Die Varianten lassen sich einzeln verwenden. Für den Betrieb ist Python hier nicht erforderlich. Der Abgleich verändert keine installierten Apps und veröffentlicht keine neuen Versionen.

Die plattformspezifischen Anweisungen stehen in [tools/claude.json](../tools/claude.json). Bei Claude und Antigravity bleiben eigene Manifestfelder erhalten, die Version wird übernommen. Die Anleitungen und der Marketplace-Katalog werden separat gepflegt. Der Abgleich vergleicht generierte Fachdateien mit dem zuletzt gespeicherten Stand in tools/generated.json. Bei einem Konflikt die abweichenden Änderungen zuerst prüfen und in der passenden Quelle zusammenführen. Neue plattformspezifische Zusatzdateien müssen bei Bedarf im ZIP-Abschnitt des Skripts ergänzt werden.

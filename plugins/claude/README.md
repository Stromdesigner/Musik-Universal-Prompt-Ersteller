# Musik-Universal-Prompt-Ersteller (Claude-Plugin)

Variante des Plugins **Musik-Universal-Prompt-Ersteller** für Claude Code und die Claude-App.

## Enthaltene Bestandteile

Alle Dateien dieses Plugins liegen gebündelt in diesem Ordner:

- `.claude-plugin/plugin.json` – Plugin-Metadaten
- `.claude-plugin/marketplace.json` – Katalogeintrag für die Installation
- `skills/musikprompt/SKILL.md` – Haupt-Skill (`musikprompt`)
- `skills/musikprompt/references/` – Musikalische Referenzen (`analyse.md`, `erzaehlmodelle.md`, `felder.md`, `gesang.md`, `kulturen.md`, `praxis.md`, `reparatur.md`, `test.md`, `werk.md`)
- `LICENSE` – Stromdesigner-Creator-Lizenz
- `README.md` – Diese Anleitung

## Installation

### Wo soll das Plugin funktionieren?

Frage vor der Installation ausdrücklich: „Soll das Plugin überall in deinem Konto verfügbar sein, auch im Chat und auf dem Handy, oder nur auf diesem Computer?“ Installiere nicht ungefragt nur lokal. Sage am Ende, wo das Plugin verfügbar ist.

- **Überall:** Das Plugin wird im Konto gespeichert. Es gilt dann im Web, in der App, auf dem Handy und in Claude Code.
- **Nur auf diesem Computer:** Das Plugin wird lokal in Claude Code installiert. Im Chat und auf dem Handy erscheint es dann nicht.

### Überall im Konto

**Mit Claude Code:** Das Programm lädt den Ordner `plugins/claude` herunter, erstellt eine Kopie ohne die Datei `.claude-plugin/marketplace.json` und speichert diese Kopie mit dem Werkzeug `SavePlugin` im Konto. Mit der Datei lehnt das Werkzeug den Ordner ab.

**Von Hand:** Dieselbe Kopie als ZIP-Datei packen. Auf der [Plugin-Seite von Claude](https://claude.ai/customize/plugins) **Add** und dann **Upload plugin** wählen.

Danach einen neuen Chat beginnen. Spätere Änderungen auf GitHub kommen nicht automatisch im Konto an. Für ein Update die neue Version erneut speichern.

### Nur auf diesem Computer

```bash
claude plugin marketplace add https://raw.githubusercontent.com/Stromdesigner/Musik-Universal-Prompt-Ersteller/main/plugins/claude/.claude-plugin/marketplace.json
```

```bash
claude plugin install musik-universal-prompt-ersteller@stromdesigner-musikprompt
```

Zum Ausprobieren ohne Installation im Hauptordner des Repositorys starten:

```bash
claude --plugin-dir ./plugins/claude
```

## Verwendung

Die Plattform wählt den Skill bei passenden Musikwünschen selbst aus. Gezielt startest du ihn mit `/musik-universal-prompt-ersteller:musikprompt`, zum Beispiel:

```text
/musik-universal-prompt-ersteller:musikprompt Die Musik soll sich allmählich verändern, aber ihr Grundgefühl behalten.
```

- „Überarbeite meinen Musikprompt und erhalte meine Vorgaben.“
- „Zeige Einstellungen“ und „Profil exportieren“ funktionieren wie im Original.

Das Plugin erstellt Text. Es ist mit keinem Musikdienst verbunden und erzeugt kein Audio.

## Änderungen gegenüber dem Original

Diese Bearbeitung basiert auf Musik-Universal-Prompt-Ersteller von Stromdesigner (https://github.com/Stromdesigner/Musik-Universal-Prompt-Ersteller). Geändert wurde:

- Plugin-Metadaten und Beschreibung für die automatische Auswahl
- Neuer Abschnitt „Arbeitsweise“ in `SKILL.md` zu Referenzen, verbundenen Musikdiensten, Webzugriff, Ausgabe und Profil

Die musikalischen Regeln in `SKILL.md` und alle neun Referenzen sind unverändert übernommen.

Quelle: https://github.com/Stromdesigner/Musik-Universal-Prompt-Ersteller

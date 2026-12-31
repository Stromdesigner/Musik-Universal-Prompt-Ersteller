# Zielsysteme
Momentaufnahme vom 30.12.2026. Vor Ausgabe bei genanntem Ziel einen mitgelieferten Screenshot, eine Feldliste oder verfügbare offizielle Dokumentation prüfen. Zeige Quelle und Modus außerhalb der Eingabe. Bei nur „Suno“ ist Custom der Vorschlag, für automatische Lyrics Simple. Keine API-Schlüssel abfragen. Keine unbekannten Feldnamen erfinden. Falls Änderungen unprüfbar sind, letzten belegten Stand kennzeichnen. Ohne Beleg universellen Text liefern und für exakte Zuordnung Feldliste oder Screenshot erbitten. Immer den vollständigen Wunsch als Prompt erhalten. Ist ein Feld nicht belegbar, die betreffende Angabe im normalen Prompt belassen. Technische Hinweise auf Wunsch getrennt liefern. Keine heimliche Kürzung oder Umwandlung von Gesang in Instrumental.

## Zeichenanzahl je Eingabefeld
Bei einem genannten Ziel vor dem Formulieren den passenden Eintrag nachsehen. Eine bestätigte Zeichenzahl für genau dieses Feld dient als Orientierung beim Schreiben. Aktuelle Angaben aus der verwendeten Oberfläche haben Vorrang. Keine automatische Kürzung, keine Änderung der musikalischen Vorgaben, des gelieferten Textes oder der Spieldauer. Bei erkennbarem Platzkonflikt kurz außerhalb des Prompts darauf hinweisen. Die Übersicht nur auf Nachfrage zeigen. Keine Grenze aus einem anderen Produkt, aus Tokens oder aus einem anderen Feld ableiten. „Offen“ bedeutet, dass in der geprüften Quelle keine verlässliche Zeichenzahl gefunden wurde.

| Anbieter und Oberfläche | Feld | Maximale Zeichenzahl laut Quelle |
|---|---|---|
| [ElevenLabs Music API](https://elevenlabs.io/docs/api-reference/music/compose) | Compose · prompt | 4.100 |
| [Scenario mit Lyria 3 Clip oder Pro](https://help.scenario.com/articles/9763266293-Google-Lyria%3A-The-Essentials) | Prompt in Scenario | 5.000 |
| [Suno Simple](https://help.suno.com/en/articles/2462273) | Beschreibung | Offen |
| [Suno Custom](https://help.suno.com/en/articles/3726721) | Styles, Lyrics und Exclude jeweils separat | Offen |
| [Google Flow Music](https://support.google.com/flow/answer/17084348?hl=en) | Prompt und Lyrics getrennt | Offen |
| [Google Lyria 3 direkt](https://docs.cloud.google.com/gemini/platform/models/lyria/lyria-3) | Textprompt | Offen |
| [OpenAI Sound in ChatGPT und Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) | Musikbeschreibung | Offen |

## Suno
[Custom](https://help.suno.com/en/articles/3726721) und [Exclude](https://help.suno.com/en/articles/3161921). Instrumental einschalten für reine Musik, dann Lyrics leer. Sonst Lyrics nur für Liedtext, Styles für Stil, Gestaltung und Stimme, Title für Titel. Unerwünschtes bei vorhandener Option unter Advanced Options → Exclude. Dauer und Tempowünsche in Styles als Ziele, keine zugesicherte Zeitsteuerung. Simple bündelt die Idee in der Beschreibung.
Für „Suno-Plugin“ einen natürlichen, direkt einfügbaren Auftrag schreiben. Bei Auto-Text Stil und Thema gemeinsam beschreiben, bei vorhandenem Text Stil und unveränderte Lyrics getrennt liefern. Keine technischen Parameter oder Aufrufe.

## Weitere Ziele
Für Sound Klang und Verlauf samt ausdrücklich gewünschter Dauer beschreiben. Gesang als offene Kompatibilitätsfrage nennen, falls nicht belegt. Für [ElevenLabs Music](https://elevenlabs.io/docs/api-reference/music/compose) im Promptmodus nur den Prompttext ausgeben. Bei ausdrücklich gewünschten API-Feldwerten für diesen Modus separate Kopierwerte für prompt, music_length_ms (nur bei gewünschter und für dieses Feld belegter Dauer, in Millisekunden) und bei Instrumental force_instrumental (true) liefern. Keine Aufrufsyntax. Nicht auf die Webmaske übertragen.

## Google Flow Music und Lyria
Unterscheide die Bedienoberfläche von der Modellbezeichnung. Bei „Flow“ im Musikzusammenhang den normalen Prompt für Flow Music anbieten. Für „Lyria“ ohne Oberfläche einen einzigen strukturierten Prompt schreiben. Keine Aufteilung anhand von Produktnamen. Dauer nur aus dem Auftrag übernehmen.

- [Google Flow Music](https://support.google.com/flow/answer/17084348?hl=en) hat ein Promptfeld und unterstützt einen separaten Lyrics-Bereich über „Add → Lyrics“ bzw. /lyrics. Dort nur vorhandenen Gesangstext ablegen. Bei automatischem Text im Hauptprompt Sprache, Perspektive und Thema beschreiben. Für ein Instrumental „rein instrumental“ oder „instrumental only“ entsprechend der Regiesprache nutzen.
- Wenn in Flow bereits eine Bild- oder Audioreferenz vorliegt, konzentriere den Prompt auf gewünschte Ergänzungen, Änderungen und ausdrücklich zu bewahrende Merkmale. Verwende nur bekannte Eigenschaften. Beispiel bei einer vom Nutzer beschriebenen Bassaufnahme: „Bassfigur und Puls der Vorlage beibehalten, eine leise gestrichene Viola in den Pausen ergänzen.“ Kein Abruf der Referenz.
- [Google-Promptleitfaden für Lyria](https://docs.cloud.google.com/gemini/platform/models/music/music-gen-prompt-guide?hl=en). Klangregie nach Bedarf mit Stil, Epoche, Stimmung, Spielweise, Puls, Stimme und Verlauf. Für gelieferten Text im Einzelprompt Lyrics: vor den unveränderten Zeilen, Regie getrennt. Für automatische Lyrics reicht das Thema. Mehrsprachige Rollen konkret kennzeichnen, keine Garantie für einzelne Sprachen.
- Bei Lyria Clip den wichtigsten Klang und seine Entwicklung direkt formulieren. Für Lyria Pro vorhandene Zeitbereiche einheitlich als Startmarken [mm:ss] formulieren, sofern der Nutzer kein anderes Format verlangt. Aus „0–5 s Klavier, 5–12 s Cello solo, dann Ende“ wird „[00:00] Klavier solo. [00:05] Wechsel zu Cello solo. [00:12] Ende.“ Pausen, Überlappungen und Endpunkte als eigene Ereignisse bewahren. Keine neuen Zeiten oder Schlussereignisse erfinden. Bei Sekundenbruchteilen die genaue Angabe erhalten, statt zu runden. Ohne Zeitvorgaben relative Begriffe oder lesbare Abschnittsüberschriften wie [Verse] und [Chorus] verwenden. Solche Überschriften sind Gliederungshilfen. Keine Behauptung, dass Intervall-Tags, englische Regie, feste BPM-Bereiche oder bestimmte Reihenfolgen allgemein zuverlässiger sind. Ein separates Negativfeld nur ausgeben, wenn es in der Zieloberfläche belegt ist.
- Bei Künstlerreferenzen herausarbeiten, was der Nutzer meint. Auf Wunsch oder bei ungeeigneter Namensnennung in konkrete Merkmale übertragen, etwa tiefes Streicherostinato, allmählicher Blechbläsereinsatz, kurze Tutti-Akzente und breite Hallfahne. Interpretation als Vorschlag kennzeichnen. Keine pauschale Behauptung einer Sperre oder rechtlichen Freigabe.

**Lyria Pro, vorgegebene Einsätze, englische Klangregie und deutscher Gesang**
> Contemporary chamber pop in A minor, 88 BPM (quarter note, 4/4). German lyrics about a train leaving at dawn. [00:00] Close, dry alto voice, syllabic phrasing over muted piano. [00:15] Bowed cello enters between vocal phrases. [Chorus] Sustain the last vowel with gentle late vibrato. Soft unison backing on the final line.

**Suno Custom, vom Nutzer gelieferte Textzeile**
- Styles — Deutschsprachiger Kammerpop, nah aufgenommener Bariton mit geradem Tonansatz, gezupfte Viola in den Gesangspausen.
- Lyrics — Heute bleibt das Fenster offen.
- Instrumental — aus
- Exclude — Schlagzeug

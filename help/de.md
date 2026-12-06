# Audio-SWARM-Hilfe

-   [Inhaltsverzeichnis](#contents)

**Audio-SWARM**: Werkzeug zum Erstellen von Wellenformen und Albumcovern.

Audio-SWARM erstellt Wellenformgrafiken und andere Audiovisualisierungen, verarbeitet Artwork stapelweise und kann Grafiken in unterstützte Audio- und Videodateien einbetten.

-   **🎨 Wellenform-Generator** erstellt herkömmliche Balken-Wellenformen oder lineare Sinuswellen.
-   **🔵 Kreisförmige Wellenform** erstellt kreisförmige Balken-Wellenformen, Radialspektren, minimalistische kreisförmige Liniengrafiken und kreisförmige Sinuswellen.
-   **🖼️ Cover-Art-Zuordnung** ordnet vorhandene Bilder Audiodateien zu und bettet Coverbilder ein, sofern das Format dies unterstützt.
-   **🎬 Video-Poster** ordnet Bilder Videodateien zu und fügt sie als Poster-Artwork in unterstützte Videocontainer ein.

Der Arbeitsbereich **📤 Ausgabeformat** steuert Bildformate, Transparenz, einfarbige Hintergründe und Hintergrundbilder. Audio-SWARM kann Rasterbilder und skalierbare Vektorgrafiken exportieren. Mit **Nur Bilder erzeugen, nichts einbetten** wird das Einbetten von Coverbildern in Audiodateien übersprungen; es werden ausschließlich Bilddateien erstellt.

Die erstellten Grafiken eignen sich für Albumcover, gerahmte Wellenformgrafiken, Wandbilder und großformatige Drucke. Die maximalen Abmessungen hängen vom Arbeitsbereich und Modus ab: Der Wellenform-Generator und die Bildgrößenanpassungen unterstützen Abmessungen bis zu 12.000 Pixeln; kreisförmige Grafiken unterstützen bis zu 12.000 × 12.000 Pixel.

## Inhalt <!-- anchor: contents -->

- [1. Was ist Audio-SWARM?](#what-is-swarm)
  ├── [Bildausgabe](#image-output)
  └── [Coverbilder einbetten und Audiodaten erhalten](#embedding-artwork-and-preserving-audio)
- [2. Schnellstart](#quick-start)
  ├── [Informationen zu Schiebereglern](#about-sliders)
  └── [Warnung zu Vertical Flow](#warning-about-vertical-flow)
- [3. Die Benutzeroberfläche verstehen](#interface)
  └── [Arbeitsbereich Ausgabe](#output-format-workspace)
- [4. Wellenform-Generator](#sound-wave-maker)
  ├── [Leinwand & Auflösung](#canvas-resolution)
  ├── [Wellenformstil](#waveform-style)
  ├── [Sinusförmig](#sinusoidal)
  ├── [Farben](#colors)
  └── [Ausgabe](#output-format)
- [5. Kreisförmige Wellenform](#circular-waveform)
  ├── [Gemeinsame Einstellungen](#shared-settings)
  ├── [Modus: Kreiswellenform](#mode-circular-waveform)
  ├── [Modus: Radialspektrum](#mode-radial-spectrum)
  ├── [Modus: Minimalistische Kreiswellenform](#mode-minimal-circular-waveform)
  ├── [Modus: Sinuswelle](#mode-sinusoidal-wave)
  └── [Gemeinsame Farb- und Ausgabeeinstellungen](#shared-colors-and-output-settings)
- [6. Cover-Art-Zuordnung](#bulk-artwork-linker)
  ├── [Bildgrößenanpassung](#image-resizing)
  └── [Audioausgabe](#audio-output)
- [7. Video-Poster](#video-poster)
  ├── [Bildgrößenanpassung](#image-resizing-1)
  └── [Videoausgabe](#video-output)
- [8. Stapelverarbeitung und Ausgabeordner](#batch-output)
- [9. Auflösung und Leistung](#resolution-performance)
- [10. Referenz zu Farben und Geometrie](#colors-geometry)
- [11. Kommandozeilenschnittstelle](#command-line)
- [12. Fehlerbehebung](#troubleshooting)
- [13. Sprachen und Beiträge](#languages-contributions)
- [14. Das Übersetzungstool von Audio-SWARM](#translation-tool)
  ├── [Eine Übersetzung erstellen](#creating-a-translation)
  ├── [Übersetzungsoberfläche](#translation-interface)
  ├── [Wichtig!](#important)
  ├── [Übersetzungsprojekte](#translation-projects)
  ├── [Die drei Schaltflächen am unteren Rand](#the-three-buttons-at-the-bottom)
  └── [Tipps für Übersetzer](#tips-for-translators)
- [15. Übersetzung einreichen](#submit-translation)
- [Hilfedatei übersetzen](#translate-the-help-file)

## 1. Was ist Audio-SWARM? <!-- anchor: what-is-swarm -->

**Audio-SWARM** erstellt Grafiken aus Audiodateien und kann Coverbilder in unterstützte Audio- und Videoformate einbetten. Die wichtigsten Arbeitsbereiche sind:

-   **🎨 Wellenform-Generator** erstellt herkömmliche Wellenformbalken oder eine Sinuswelle. Er bietet vertikalen oder horizontalen Farbfluss, Balkengeometrie, Farben, Farbverläufe und Auflösungseinstellungen.
-   **🔵 Kreisförmige Wellenform** erstellt kreisförmige Wellenformbalken, Radialspektrum-Visualisierungen, minimalistische kreisförmige Liniengrafiken und sinusförmige Wellen, die ringförmig angeordnet sind.
-   **📤 Ausgabeformat** steuert Bildformat, Transparenz, einfarbige Hintergründe und Hintergrundbilder für Wellenformgrafiken.
-   **🖼️ Cover-Art-Zuordnung** ordnet vorhandene Bilder den Audiodateien im ausgewählten Ordner zu und bettet Coverbilder ein, sofern das Audioformat dies unterstützt. Die Dateien werden nach alphabetisch sortierten Dateinamen zugeordnet.
-   **🎬 Video-Poster** ordnet Bilder Videodateien zu und fügt das Bild als Poster-Artwork ein, sofern der Videocontainer dies unterstützt.
-   **📘 Hilfe / Über / Übersetzung** enthält die Dokumentation, Informationen zur Anwendung und das Übersetzungstool.

### Bildausgabe <!-- anchor: image-output -->

Der Wellenform-Generator und die Kreisförmige Wellenform unterstützen **PNG, JPG, WEBP, SVG und PDF**. SVG und PDF sind Vektorformate und bleiben skalierbar. PNG unterstützt Transparenz. JPG unterstützt keine Transparenz; bei Auswahl von JPG wird die Transparenzoption automatisch deaktiviert. WEBP, SVG und PDF können nicht direkt als Audio-Cover eingebettet werden. Wenn das Einbetten von Audio-Artwork mit einem dieser Formate angefordert wird, verwendet Audio-SWARM eine PNG-Kopie für das eingebettete Cover und behält das ausgewählte Format für die separate Bilddatei bei.

### Coverbilder einbetten und Audiodaten erhalten <!-- anchor: embedding-artwork-and-preserving-audio -->

Sofern unterstützt, bettet Audio-SWARM Coverbilder in eine neue Ausgabekopie von **MP3-, OGG/OGA-, FLAC-, M4A- und AIFF/AIF**-Audiodateien ein. Für das Einbetten von Coverbildern in OGG/OGA und AIFF/AIF wird das optionale Python-Paket `mutagen` benötigt. WAV bettet in diesem Arbeitsablauf keine Coverbilder ein; die Audiodatei und das Bild werden nebeneinander gespeichert.

**Rohes AAC wird separat behandelt:** Audio-SWARM legt den ursprünglichen AAC-Audiostream in einen M4A-Container und erstellt eine Datei mit der Endung `_with_art.m4a`. Der Audiostream selbst wird weder neu kodiert noch neu abgetastet.

Audio-SWARM verändert die Quelldatei nicht. Wenn eine Ausgabedatei mit eingebettetem Cover erstellt wird, kopiert Audio-SWARM den ursprünglichen kodierten Audiostream, ohne ihn neu zu kodieren oder neu abzutasten. Zur Berechnung der Wellenform kann eine temporäre Analysekopie verwendet werden. Diese wird anschließend gelöscht und nicht als gespeicherte Audioausgabe verwendet.

## 2. Schnellstart <!-- anchor: quick-start -->

1.  **Eingabe auswählen.** Wählen Sie im **🎨 Wellenform-Generator** oder in der **Kreisförmigen Wellenform** eine unterstützte Audiodatei oder einen Ordner für die Stapelverarbeitung aus. Verwenden Sie Browse oder ziehen Sie eine unterstützte Datei bzw. einen Ordner auf das Audio-SWARM-Fenster.
    -   **🖼️ Cover-Art-Zuordnung** benötigt einen Ordner mit Audiodateien und Coverbildern.
    -   **🎬 Video-Poster** benötigt einen Ordner mit Videodateien und zugehörigen Posterbildern.
2.  **Arbeitsbereich auswählen:** Wellenform-Generator, Kreisförmige Wellenform, Ausgabe, Cover-Art-Zuordnung oder Video-Poster.
3.  Passen Sie die Einstellungen an. Wenn Sie unsicher sind, verwenden Sie die Standardwerte. Wellenform-Generator und Kreisförmige Wellenform verwenden standardmäßig PNG. Unter **📤 Ausgabeformat** können Sie ein anderes Format wählen oder einen Hintergrund konfigurieren.
4.  Klicken Sie auf die Generierungs- oder Verarbeitungsschaltfläche. Beobachten Sie Status, Fortschrittsbalken und Protokoll am unteren Rand. Durch das Ablegen einer Datei oder eines Ordners wird nur die Eingabe ausgewählt; die Verarbeitung startet dadurch nicht.
5.  Prüfen Sie nach Abschluss den Ausgabeordner, der im Protokoll oder in der Abschlussmeldung genannt wird.

Wellenform-Generator und Kreisförmige Wellenform verarbeiten Ordner rekursiv und übernehmen die Unterordnerstruktur der Quelle in der Ausgabe. Cover-Art-Zuordnung und Video-Poster ordnen Dateien im ausgewählten Ordner anhand separat sortierter Dateilisten zu. Sie erraten nicht, welches Bild zu welcher Datei gehört. Achten Sie daher darauf, dass die alphabetische Reihenfolge die gewünschten Paare ergibt.

### Informationen zu Schiebereglern <!-- anchor: about-sliders -->

![Schieberegler können sehr präzise sein, wenn Sie neben den Reglergriff klicken](images/beside-cursor.png "align=center caption=alt")

Wählen Sie zunächst den gewünschten Wert und passen Sie ihn anschließend fein an, indem Sie neben den Reglergriff klicken.

### Warnung zu Vertical Flow <!-- anchor: warning-about-vertical-flow -->

![Warnung zu Vertical Flow](images/warning-vertical-flow.png "align=center caption=alt")

Unter **Wellenform-Generator → Wellenformstil → Vertikal (Farbwechsel mit der Höhe)** kann die Verarbeitung deutlich länger dauern als bei anderen Optionen, insbesondere bei mehrfarbigen Farbverläufen. Während das Bild gerendert wird, wird das Protokoll möglicherweise nur langsam aktualisiert. Große Bilder und große Stapel benötigen mehr Zeit. Warten Sie, bis der Vorgang abgeschlossen ist, bevor Sie die Anwendung schließen. Oder holen Sie sich einen Kaffee.

## 3. Die Benutzeroberfläche verstehen <!-- anchor: interface -->

Audio-SWARM ist im linken Bereich in Arbeitsbereiche gegliedert:

-   **Wellenform-Generator:** lineare Wellenformbalken oder eine lineare Sinuswelle.
-   **Kreisförmige Wellenform:** kreisförmige Wellenform, Radialspektrum, minimalistische Kreiswellenform oder kreisförmige Sinuswelle.
-   **Ausgabe:** Bildformat, Transparenz, einfarbige Hintergrundfarbe und Hintergrundbildoptionen.
-   **Cover-Art-Zuordnung:** ordnet Bilddateien Audiodateien in einem Ordner zu.
-   **Video-Poster:** ordnet Bilddateien Videodateien in einem Ordner zu.
-   **Hilfe / Über / Übersetzung:** Dokumentation, Anwendungsinformationen und Übersetzungstools.

Das Kontrollkästchen **Nur Bilder erzeugen** in der Seitenleiste weist den Wellenform-Generator und die Kreisförmige Wellenform an, Bilddateien ohne Einbetten von Artwork in Audiodateien zu erstellen.

### Arbeitsbereich Ausgabe <!-- anchor: output-format-workspace -->

-   **Ausgabe-Bildformat:** PNG, JPG, WEBP, SVG oder PDF auswählen. SVG und PDF bleiben skalierbare Vektorformate.
-   **Transparenz:** für Formate verfügbar, die Transparenz unterstützen. Bei JPG wird die Transparenz automatisch deaktiviert.
-   **Hintergrundfarbe auswählen:** wählt eine einfarbige Hintergrundfarbe. Die Farbauswahl ist gesperrt, solange Transparenz aktiviert ist.
-   **Hintergrundbild auswählen:** wählt ein Bild aus, das hinter der Wellenform angezeigt wird. Ein Hintergrundbild kann mit jedem Ausgabeformat verwendet werden. Für die Verarbeitung wird eine Arbeitskopie des Hintergrundbildes so skaliert, dass seine längste Seite höchstens 6.000 Pixel misst. Die endgültigen Abmessungen des Artworks werden dadurch nicht reduziert.
-   **Füllen (zuschneiden):** füllt die Leinwand mit dem Hintergrundbild und schneidet es bei Bedarf zu.
-   **Kacheln (Muster):** wiederholt das Hintergrundbild über die gesamte Leinwand.
    Legen Sie die Anzahl der Spalten, den Abstand und die Deckkraft fest. **Zeilen exakt einpassen (leicht gestreckt, kein Rand)** passt das Muster ohne Ränder an die verfügbaren Zeilen an. Ist diese Option deaktiviert, bleiben die Bildproportionen erhalten und es können Ränder entstehen.
-   **Bilder neben eingebetteten Audiodateien behalten:** standardmäßig aktiviert. Wenn diese Option aktiviert ist, bleibt die separate Bilddatei in voller Auflösung nach erfolgreichem Einbetten des Audio-Artworks erhalten. Wenn sie deaktiviert ist, wird sie nach erfolgreichem Einbetten gelöscht. Schlägt das Einbetten fehl, bleibt die separate Bilddatei erhalten.

Weitere Elemente der Benutzeroberfläche:

-   **Eingabepfad und Browse:** wählt eine Datei oder einen Ordner für den aktiven Arbeitsbereich aus.
-   **Ziehen und Ablegen:** legt eine unterstützte Audiodatei oder einen Ordner auf der Anwendung ab, um die Eingabe auszuwählen. Unter **📤 Ausgabeformat** wird durch Ablegen eines Bildes dieses als Hintergrundbild ausgewählt. Andere Dateien können dort nicht abgelegt werden.
-   **Sprachauswahl:** ändert die Sprache der Benutzeroberfläche und lädt das entsprechende Hilfedokument, sofern vorhanden. Fehlt ein übersetztes Hilfedokument, verwendet Audio-SWARM die englische Version.
-   **Fortschrittsbalken und Statuszeile:** zeigen den aktuellen Vorgang und dessen Fortschritt an.
-   **Protokoll:** zeichnet gefundene Dateien, erstellte Ausgaben, Warnungen und Fehler auf.
-   **Abbrechen:** fordert einen laufenden Stapel auf, anzuhalten. Eine Datei, die gerade gerendert oder kodiert wird, muss möglicherweise ihren aktuellen Arbeitsschritt abschließen, bevor der Abbruch wirksam wird.

Einige Einstellungen werden gemeinsam genutzt. Dazu gehören insbesondere Farben, Verlaufsrichtung, Ausgabeformat, Transparenz und Hintergrundoptionen. Die im Wellenform-Generator ausgewählte Wellenformgeometrie wirkt sich ebenfalls auf die kreisförmigen Balkenmodi aus. Ändern Sie die gemeinsamen Einstellungen, kehren Sie zum gewünschten Arbeitsbereich zurück und starten Sie dort die Generierung.

Einige Seiten sind höher als das Fenster. Verwenden Sie die vertikale Bildlaufleiste oder das Mausrad, um weiter unten liegende Steuerelemente zu erreichen.

## 4. Wellenform-Generator <!-- anchor: sound-wave-maker -->

![Beispiel einer Wellenform mit vertikalem Farbverlauf](images/sound-wave-maker.png "align=center caption=alt")

Der Wellenform-Generator erstellt aus jeder unterstützten Audiodatei ein Bild. Die Unterregisterkarten gruppieren die Steuerelemente nach ihrem Zweck.

Bei der Ordnerverarbeitung werden die Ausgabedateien in `Waveform_Outputs` abgelegt; die Unterordnerstruktur der Quelle wird darunter gespiegelt. Wenn **Nur Bilder erzeugen** aktiviert ist, werden die Bilder in `Images_only` gespeichert. Bei einer einzelnen Eingabedatei wird die Ausgabe neben der Quelldatei abgelegt.

### Leinwand & Auflösung <!-- anchor: canvas-resolution -->

-   **Canvas-Voreinstellungen:** wählt eine vordefinierte Leinwandgröße und ein Seitenverhältnis. Bei Auswahl einer Voreinstellung werden Breite und Höhe festgelegt.
-   **Leinwandbreite / Leinwandhöhe:** legt die Bildabmessungen zwischen 10 und 12.000 Pixeln fest.
-   **Anzahl der Balken:** steuert die Anzahl der Balken zwischen 20 und 650. Weniger Balken ergeben eine einfachere, weniger dichte Wellenform; mehr Balken erzeugen eine dichtere Wellenform und können die Verarbeitungszeit erhöhen.
-   **Auflösung der Verlaufssegmente:** steuert die Anzahl der Farbsegmente für die Darstellung von Farbverläufen, zwischen 5 und 200. Mehr Segmente können weichere Übergänge erzeugen, aber die Verarbeitungszeit erhöhen, insbesondere bei Vertikal.
-   **DPI (Druckauflösung):** legt die Metadaten zur Druckauflösung des Bildes fest. Die Pixelabmessungen werden dadurch nicht verändert. Bei gleicher Pixelgröße führt ein höherer DPI-Wert zu einem kleineren physischen Druck.

### Wellenformstil <!-- anchor: waveform-style -->

**Verlaufsrichtung**

-   **Vertikal (Farbwechsel mit der Höhe)** ordnet die Verlaufsfarben entlang der Höhe jedes Balkens an.
-   **Horizontal (Farbwechsel von links nach rechts)** ordnet die Farben entlang der Wellenform von links nach rechts an.

**Wellenformgeometrie**

-   **Klassische Balken (flache Oberseite):** rechteckige Balken mit flachen Enden.
-   **Abgerundete Kapseln:** Balken mit abgerundeten Enden.
-   **Kreisförmige Spitzen:** schmale Stiele mit einer runden Kappe an jeder Spitze.
-   **Spitze Zacken:** Balken, die zu spitzen Enden zulaufen.
-   **Pfeilspeer (schmaler Schaft mit Spitze):** Balken mit pfeilförmigen Spitzen.

Jeder Balken stellt die Amplitude des Audiosignals über einen kurzen Zeitraum dar. Seine Höhe spiegelt den Signalpegel wider; die Geometrieeinstellung bestimmt, wie die Spitze des Balkens gezeichnet wird.

### Sinusförmig <!-- anchor: sinusoidal -->

Wenn Sie die Unterregisterkarte **Sinusförmig** auswählen, werden die herkömmlichen Balken durch eine kontinuierlich schwingende Welle ersetzt. Für lineare und kreisförmige Sinusmodi stehen dieselben Einstellungen zur Verfügung; im kreisförmigen Modus kommen Einstellungen für den Ringradius hinzu.

-   **Schwingungszyklen:** legt die Anzahl vollständiger Wellenzyklen entlang der Linie fest. Der verfügbare Bereich reicht von 1 bis 1.000.
-   **Amplitude:** steuert die Größe der Schwingungen innerhalb des verfügbaren Zeichenbereichs.
-   **Kompression:** verändert die Verteilung der Zyklen entlang der Linie.
    Positive Werte konzentrieren die Zyklen in der Mitte; negative Werte konzentrieren sie an den Enden; bei null ist die Verteilung gleichmäßig.
-   **Wellenform:** wählt **Sinus**, **Dreieck**, **Sägezahn** oder **Rechteck**.
-   **Spitzenrundung:** verändert den Charakter der Spitzen. Bei einer Sinuswelle führen niedrigere Werte zu einer spitzeren Form und höhere Werte zu einer runderen Form. Bei anderen Wellenformen wird damit der harmonische Charakter angepasst.
-   **Hüllkurve:** steuert, wie sich die Amplitude der Welle entlang ihrer Länge verändert:
    -   **Audio folgen:** folgt dem Amplitudenprofil des Audios.
    -   **Weich:** glättet die audioabhängigen Amplitudenänderungen.
    -   **Scharf:** verstärkt den Kontrast zwischen leiseren und lauteren Audiopassagen.
    -   **Glocke:** verwendet ein audioabhängiges Profil mit Schwerpunkt in der Mitte.
    -   **Ränder:** verwendet ein audioabhängiges Profil mit Schwerpunkt an den Enden.
    -   **Einblenden:** verwendet ein audioabhängiges Profil, das am Anfang ansteigt.
    -   **Ausblenden:** verwendet ein audioabhängiges Profil, das zum Ende hin abfällt.
    -   **Flach:** erzeugt eine konstante Amplitude und verwendet das Audiosignal nicht. Dadurch entsteht eine gleichmäßige, saubere Welle, mit der sich die anderen Sinuseinstellungen überprüfen lassen.
-   **Linienbreite:** steuert die Stärke der gerenderten Linie.

Der lineare Sinusmodus verwendet die Leinwandabmessungen, Farben, Verlaufseinstellungen und Ausgabeoptionen des Wellenform-Generators. Wenn die Unterregisterkarte Sinusförmig aktiv ist, wird anstelle der herkömmlichen Balken die Sinuswelle gerendert.

### Farben <!-- anchor: colors -->

Auf der Unterregisterkarte Farben können Sie einen Farbverlauf erstellen oder eine einzelne Volltonfarbe verwenden.

-   **Farbfelder:** jede Schaltfläche „Farbe #“ steht für einen Farbstopp. Klicken Sie darauf, um die Farbauswahl zu öffnen. Die Vorschauleiste zeigt, wie die ausgewählten Farben ineinander übergehen.
-   **Farbknoten hinzufügen:** fügt einen weiteren Farbstopp hinzu. Es werden bis zu 24 Knoten unterstützt.
-   **Letzten Knoten entfernen:** entfernt einen Farbstopp. Im Verlaufsmodus bleiben mindestens zwei Knoten erhalten.
-   **Verlaufsrichtung umkehren:** kehrt die Reihenfolge der Verlaufsfarben um.
-   **Einfarbig:** verwendet für die gesamte Wellenform eine ausgewählte Farbe ohne Verlaufssegmente. Das ist schneller, insbesondere bei Vertikal. In diesem Modus sind das Umkehren der Verlaufsrichtung und die Verarbeitung von Verlaufssegmenten deaktiviert.

### Ausgabe <!-- anchor: output-format -->

Verwenden Sie den separaten Arbeitsbereich **📤 Ausgabeformat**, um PNG, JPG, WEBP, SVG oder PDF auszuwählen, Transparenz zu konfigurieren und einen einfarbigen Hintergrund oder ein Hintergrundbild festzulegen. Weitere Informationen finden Sie in der Beschreibung des Arbeitsbereichs Ausgabe sowie unter den gemeinsamen Einstellungen im Abschnitt Kreisförmige Wellenform.

## 5. Kreisförmige Wellenform <!-- anchor: circular-waveform -->

![Kreisförmige Wellenform nach außen --- Geometriestil Abgerundete Kapseln](images/circular-waveform.png "align=center caption=alt")

Die Kreisförmige Wellenform erstellt kreisförmige Visualisierungen aus Audiodateien. Wählen Sie einen der verfügbaren Modi aus.

### Gemeinsame Einstellungen <!-- anchor: shared-settings -->

-   **Ausgabegröße (quadratische Pixel):** legt die quadratischen Bildabmessungen fest, zwischen 256 und 12.000 Pixeln pro Seite.
-   **Drehung (Grad):** dreht das erstellte Artwork von 0° bis 359°.

### Modus: Kreiswellenform <!-- anchor: mode-circular-waveform -->

Zeigt Wellenformbalken an, die kreisförmig angeordnet sind.

-   **Innenradius:** steuert die Größe des freien Bereichs in der Mitte.
-   **Nach außen / Nach innen:** legt fest, ob sich die Balken von der kreisförmigen Grundlinie weg, zur Mitte hin oder in beide Richtungen erstrecken. Mindestens eine Richtung bleibt ausgewählt.
-   **Wellenformgeometrie:** verwendet die unter Wellenform-Generator → Wellenformstil ausgewählte Geometrie.

### Modus: Radialspektrum <!-- anchor: mode-radial-spectrum -->

Zeigt die Frequenzenergie des Audios als radial angeordnete Balken rund um einen Kreis.

-   **Innenradius:** steuert die Größe der zentralen Öffnung.
-   **Frequenzbänder:** legt die Anzahl der rund um den Kreis dargestellten Frequenzbänder fest.
-   **Empfindlichkeit:** steuert die visuelle Stärke der Spektrumbalken.
-   **Nach außen / Nach innen:** legt die Richtung fest, in der sich die Balken erstrecken.

### Modus: Minimalistische Kreiswellenform <!-- anchor: mode-minimal-circular-waveform -->

Zeichnet eine durchgehende Linie um einen Kreis statt einzelner Balken.

-   **Basisradius:** steuert den Grundradius der Kreislinie.
-   **Wellenauslenkung:** steuert, wie weit sich die Linie von ihrem Basisradius entfernt.
-   **Linienbreite:** steuert die Stärke der Linie.

Dieser Modus verwendet weder die Auswahl der Wellenformgeometrie noch die Richtungssteuerungen Nach innen/Nach außen.

### Modus: Sinuswelle <!-- anchor: mode-sinusoidal-wave -->

Zeichnet eine durchgehende Sinuswelle um einen Ring. Es werden dieselben Steuerelemente **Schwingungszyklen**, **Amplitude**, **Kompression**, **Wellenform**, **Spitzenrundung**, **Hüllkurve** und **Linienbreite** verwendet, die im Abschnitt Wellenform-Generator → Sinusförmig beschrieben sind.

-   **Innenradius:** legt die innere Begrenzung des Rings fest.
-   **Außenradius:** legt die äußere Begrenzung des Rings fest.

Die Sinuswelle verwendet die Größe der kreisförmigen Leinwand, die Drehung, Farben, Verlaufseinstellungen und Ausgabeoptionen.

### Gemeinsame Farb- und Ausgabeeinstellungen <!-- anchor: shared-colors-and-output-settings -->

Die Kreisförmige Wellenform verwendet gemeinsam mit dem Wellenform-Generator die Farbknoten, Verlaufsrichtung, das Ausgabeformat, Transparenz, Hintergrundoptionen, DPI und die Einstellung zum Einbetten von Artwork. Die Einstellungen Vertikal und Horizontal unter Wellenform-Generator → Wellenformstil beeinflussen ebenfalls, wie Verlaufsfarben auf kreisförmige Grafiken angewendet werden.

Bei der Ordnerverarbeitung werden die Ausgabedateien in `Circular_Waveform_Outputs` abgelegt; die Unterordnerstruktur der Quelle wird darunter gespiegelt. Wenn **Nur Bilder erzeugen** aktiviert ist, werden die Bilder in `Images_only` gespeichert. Die verschiedenen kreisförmigen Modi verwenden unterschiedliche Dateinamenszusätze.

## 6. Cover-Art-Zuordnung <!-- anchor: bulk-artwork-linker -->

Die Cover-Art-Zuordnung verbindet unterstützte Audiodateien (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) mit **PNG-, JPG- oder JPEG**-Bildern im ausgewählten Ordner.

Die Audio- und Bilddateilisten werden jeweils separat sortiert und anschließend anhand ihrer Position in den Listen miteinander verknüpft. Benennen Sie die Dateien vor dem Start so um, dass die alphabetische Reihenfolge den gewünschten Zuordnungen entspricht. Das Werkzeug durchsucht nur die oberste Ebene des ausgewählten Ordners, nicht dessen Unterordner. Wenn die Anzahl der Audio- und Bilddateien unterschiedlich ist, werden nur die verfügbaren vollständigen Paare verarbeitet und eine Warnung wird protokolliert.

### Bildgrößenanpassung <!-- anchor: image-resizing -->

Die optionale Größenanpassung kann eine Voreinstellung oder benutzerdefinierte Breite und Höhe zwischen 10 und 12.000 Pixeln verwenden. Wenn das Seitenverhältnis beibehalten wird, wird das Bild in die Ziel-Leinwand eingepasst und es können Ränder hinzugefügt werden. Ist die Beibehaltung des Seitenverhältnisses deaktiviert, wird das Bild auf die exakten Zielabmessungen gestreckt. Für die Größenanpassung wird Pillow benötigt. Ist Pillow nicht verfügbar, wird das Originalbild verwendet.

### Audioausgabe <!-- anchor: audio-output -->

MP3-, OGG/OGA-, FLAC-, M4A- und AIFF/AIF-Ausgaben werden bei unterstütztem Einbetten als neue Dateien mit `_with_art` im Namen gespeichert. Rohe AAC-Eingaben werden mit dem unveränderten AAC-Audiostream in einen M4A-Container gelegt. WAV speichert in diesem Arbeitsablauf keine eingebetteten Coverbilder; Audio und Bild werden nebeneinander gespeichert. Für das Einbetten von Artwork in OGG/OGA und AIFF/AIF wird Mutagen benötigt.

**Audio-SWARM kodiert den ursprünglichen Audiostream niemals neu, verarbeitet, transformiert oder verändert ihn anderweitig.** Die Audioausgabe ist eine direkte Kopie der ursprünglichen Audiodaten, der das Artwork separat hinzugefügt wird, sofern das Einbetten unterstützt wird. Durch erneutes Kodieren geht keine Audioqualität verloren, da keine erneute Kodierung stattfindet.

Die Ergebnisse werden in `Merged_Tracks_Outputs` abgelegt.

## 7. Video-Poster <!-- anchor: video-poster -->

Video-Poster ordnet Videodateien zugehörige Artwork-Bilder zu und fügt das Bild als Poster-Artwork in das Video ein.

Unterstützte Videocontainer sind **MP4, M4V, MOV und MKV**. Unterstützte Begleitbilder sind PNG, JPG und JPEG. Das Werkzeug sortiert die Video- und Bilddateilisten separat und ordnet die Dateien anhand ihrer Position zu. Benennen Sie die Dateien bei Bedarf um, damit die alphabetische Reihenfolge den gewünschten Paaren entspricht. Es verarbeitet nur die oberste Ebene des ausgewählten Ordners und durchsucht keine Unterordner. Wenn die beiden Listen unterschiedlich viele Dateien enthalten, werden nur die verfügbaren vollständigen Paare verarbeitet und eine Warnung protokolliert.

### Bildgrößenanpassung <!-- anchor: image-resizing-1 -->

Die optionale Größenanpassung verwendet dieselben Voreinstellungen und Steuerelemente für benutzerdefinierte Abmessungen wie die Cover-Art-Zuordnung. Breite und Höhe können zwischen 10 und 12.000 Pixeln eingestellt werden. Wenn das Seitenverhältnis beibehalten wird, wird das Bild in die Ziel-Leinwand eingepasst. Andernfalls wird es auf die exakten Abmessungen gestreckt.

### Videoausgabe <!-- anchor: video-output -->

Die Ergebnisse werden in `Video_Poster_Outputs` abgelegt. Video- und Audiostreams werden ohne erneute Kodierung kopiert; das Posterbild wird dem Ausgabecontainer hinzugefügt.

## 8. Stapelverarbeitung und Ausgabeordner <!-- anchor: batch-output -->

Wellenform-Generator und Kreisförmige Wellenform verarbeiten Ordner rekursiv. Die Ausgabeordner übernehmen die Unterordnerstruktur der Quelle, sodass gleichnamige Dateien aus verschiedenen Quellordnern nicht miteinander kollidieren. Cover-Art-Zuordnung und Video-Poster verarbeiten nur die oberste Ebene des ausgewählten Ordners.

-   Wellenform-Generator: `Waveform_Outputs`
-   Kreisförmige Wellenform: `Circular_Waveform_Outputs`
-   Cover-Art-Zuordnung: `Merged_Tracks_Outputs`
-   Video-Poster: `Video_Poster_Outputs`
-   Nur Bilder erzeugen: `Images_only`

Bei einer einzelnen Audiodatei im Wellenform-Generator oder in der Kreisförmigen Wellenform wird die Ausgabe neben der Quelldatei abgelegt. Prüfen Sie vor einer großen Stapelverarbeitung den ausgewählten Ordner und den Ausgabeort. Wenn derselbe Auftrag erneut ausgeführt wird, kann eine vorhandene Ausgabedatei mit demselben Namen ersetzt werden. Erstellen Sie Sicherungskopien wichtiger Dateien und legen Sie keine nicht zugehörigen Eingabedateien in automatisch erstellten Ausgabeordnern ab.

## 9. Auflösung und Leistung <!-- anchor: resolution-performance -->

Leinwandbreite und -höhe legen die Bildabmessungen in Pixeln fest. Der Wellenform-Generator und die Bildgrößenanpassungen unterstützen Abmessungen zwischen 10 und 12.000 Pixeln. Kreisförmige Grafiken verwenden eine quadratische Leinwand mit 256 bis 12.000 Pixeln pro Seite. DPI steuert die Metadaten zur Druckauflösung und ändert nicht die Pixelabmessungen.

Größere Bilder benötigen mehr Arbeitsspeicher und Verarbeitungszeit und erzeugen größere Dateien. Eine höhere Balkenanzahl erzeugt mehr Balken und kann jeden Balken schmaler machen. Die Auflösung der Verlaufssegmente steuert die Anzahl der einzelnen Farbschritte bei segmentierten Farbverläufen. Mehr Segmente können weichere Übergänge erzeugen, benötigen aber möglicherweise mehr Zeit.

Einfarbig vermeidet die Verarbeitung von Verlaufssegmenten. Verwenden Sie für einen ersten Test eine moderate Bildgröße und eine kleine Anzahl von Eingabedateien, bevor Sie einen sehr großen Stapel rendern.

## 10. Referenz zu Farben und Geometrie <!-- anchor: colors-geometry -->

-   **Klassische Balken / Rechteck:** herkömmliche Balken mit flachen Enden.
-   **Abgerundete Kapseln:** Balken mit abgerundeten Enden.
-   **Kreisförmige Spitzen:** schmaler Stiel mit einer runden Kappe an der Spitze.
-   **Spitze Zacken:** Balken, die zu spitzen dreieckigen Spitzen zulaufen.
-   **Pfeilspeer:** schmale Schäfte mit einer deutlich pfeilförmigen Spitze.

Verwenden Sie **Vertikal**, wenn sich die Farbe entlang der Höhe jedes Balkens ändern soll. Verwenden Sie **Horizontal**, wenn sich der Farbverlauf von einer Seite der Wellenform zur anderen bewegen soll. **Einfarbig** verwendet eine einzige Farbe und vermeidet die Verarbeitung von Verlaufssegmenten. Farbknoten definieren die Farbstopps des Verlaufs; die Vorschau zeigt ihre Reihenfolge.

## 11. Kommandozeilenschnittstelle <!-- anchor: command-line -->

Audio-SWARM enthält eine Kommandozeilenschnittstelle, die denselben Verarbeitungskern wie die Desktopanwendung verwendet. Die grafische Benutzeroberfläche wird dabei nicht geöffnet.

Führen Sie die Befehle im Projektverzeichnis von Audio-SWARM aus:

`python3 -m app.cli --help`

Verfügbare Befehle:

-   `waveform` erstellt herkömmliche Wellenformbilder aus einer Audiodatei oder einem Ordner.
-   `circular` erstellt kreisförmige Wellenformen, Radialspektren oder minimalistische kreisförmige Visualisierungen.
-   `sinusoidal` erstellt eine lineare oder kreisförmige Sinuswelle.
-   `artwork` bettet Artwork in Audiospuren eines Ordners ein.
-   `languages` listet die für die CLI verfügbaren Sprachcodes auf.

Beispiele:
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```
Verwenden Sie `--lang`, um die Sprache der CLI-Meldungen auszuwählen, und `--quiet`, um routinemäßige Fortschrittsmeldungen zu unterdrücken. Um alle Optionen eines Befehls anzuzeigen, hängen Sie `--help` an, zum Beispiel:

`python3 -m app.cli sinusoidal --help`

## 12. Fehlerbehebung <!-- anchor: troubleshooting -->

-   **Keine Dateien gefunden:** Prüfen Sie, ob der Pfad korrekt ist und eine unterstützte Datei für den ausgewählten Arbeitsbereich enthält.
-   **Artwork fehlt oder Zuordnung unvollständig:** Cover-Art-Zuordnung und Video-Poster ordnen separat sortierte Listen anhand ihrer Position zu. Prüfen Sie Dateinamen und die Anzahl der Dateien in jeder Liste.
-   **Unerwarteter Ausgabeort:** Prüfen Sie die Abschlussmeldung und den Namen des Ausgabeordners des Arbeitsbereichs.
-   **Eine Datei wurde ersetzt:** Ausgabedateinamen können mit früheren Durchläufen übereinstimmen. Sichern oder verschieben Sie Ergebnisse, bevor Sie einen Stapel erneut ausführen.
-   **Einbetten fehlgeschlagen:** Prüfen Sie das Anwendungsprotokoll und vergewissern Sie sich, dass FFmpeg installiert ist und die Quelldatei lesen kann. Einige Audioformate benötigen außerdem Mutagen.
-   **Rendering langsam oder hoher Speicherverbrauch:** Verringern Sie die Pixelabmessungen, reduzieren Sie die Stapelgröße oder verwenden Sie weniger Balken und Verlaufssegmente.
-   **Hilfe in einer Sprache fehlt:** Audio-SWARM verwendet `help/en.md`, wenn die Hilfedatei der ausgewählten Sprache nicht verfügbar ist.

Wenn ein Problem weiterhin besteht, speichern Sie den Protokolltext und notieren Sie beim Melden des Problems den ausgewählten Arbeitsbereich, Modus, das Dateiformat und die verwendeten Einstellungen.

## 13. Sprachen und Beiträge <!-- anchor: languages-contributions -->

Übersetzungen der Benutzeroberfläche werden als JSON-Dateien im Ordner `languages/` gespeichert. Hilfedokumente sind Markdown-Dateien im Ordner `help/`, Informationen zur Anwendung befinden sich im Ordner `about/`. Sowohl JSON- als auch Markdown-Dateien verwenden den Sprachcode als Dateinamen, zum Beispiel `en.md` = Englisch, `fr.md` = Französisch oder `ja.md` = Japanisch.

Sie können direkt in der Audio-SWARM-Benutzeroberfläche unter **Hilfe / Über / Übersetzung → Übersetzung** zu einer Übersetzung beitragen.

## 14. Das Übersetzungstool von Audio-SWARM <!-- anchor: translation-tool -->

#### [Übersetzung auf GitHub einreichen](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

Mit dem Übersetzungstool können Sie Audio-SWARM direkt in der Anwendung in eine andere Sprache übersetzen oder eine vorhandene Übersetzung korrigieren. So können Sie sofort prüfen, ob eine übersetzte Beschriftung zu lang ist. JSON-Dateien müssen dafür nicht manuell bearbeitet werden.

![Das Übersetzungstool in Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Eine Übersetzung erstellen <!-- anchor: creating-a-translation -->

Klicken Sie auf **Neue Übersetzung**, um ein Übersetzungsprojekt zu erstellen.

Ein Dialogfeld mit zwei Sprachauswahllisten wird angezeigt:

![Eine neue Übersetzung erstellen](images/new-translation.jpg "align=center caption=alt")

-   **Übersetzen aus:** die Ausgangssprache, aus der Sie übersetzen möchten. Englisch wird empfohlen, Sie können aber auch eine andere Sprache auswählen.
    Diese Liste enthält nur Sprachen, für die in Audio-SWARM bereits eine Übersetzung vorhanden ist.
-   **Übersetzen nach:** die Sprache, in die Sie übersetzen möchten. Die Liste enthält 172 Sprachen aus dem Sprachwörterbuch. Für die Sprachliste von Audio-SWARM wird ISO 639-1 mit zweistelligen Sprachcodes verwendet. Eine Ausnahme ist `tw`, das kein offizieller ISO-639-1-Sprachcode ist. Es wird als benutzerdefinierter Code für traditionelles Chinesisch verwendet, statt zh-TW oder zh-Hant. Zur Vereinfachung wurde das System mit zweistelligen Codes beibehalten; dreistellige Codes wie `pcm` wurden vorerst zurückgestellt.

Nachdem Sie beide Sprachen ausgewählt haben, klicken Sie auf **OK**, um die Übersetzung zu erstellen.

Audio-SWARM erstellt eine neue Sprachdatei auf Grundlage einer Kopie der ausgewählten Ausgangssprache. Die neue Übersetzung enthält zunächst den ursprünglichen Text einschließlich Sonderzeichen, Emojis, Zeilenumbrüchen und Variablen wie `{filename}` oder `{value}`. Es wird nichts automatisch entfernt oder ersetzt.

Die neue Sprache wird anschließend zu Ihren Übersetzungsprojekten hinzugefügt.

### Übersetzungsoberfläche <!-- anchor: translation-interface -->

Der Editor zeigt zwei Spalten:

-   **Linke Spalte --- Quelle:** zeigt den Originaltext der unter **Übersetzen aus** ausgewählten Sprache. Diese Spalte dient als Referenz und kann nicht bearbeitet werden. Sie können Wörter oder Sätze markieren und mit %% Ctrl %% + %% C %% kopieren, falls Sie in der anderen Spalte versehentlich etwas gelöscht haben, das erhalten bleiben sollte. Mehr lässt sich in dieser Spalte nicht tun.

-   **Rechte Spalte --- Übersetzung:** zeigt den Text der Zielsprache. Hier schreiben oder korrigieren Sie Ihre Übersetzungen.

Jeder Eintrag entspricht dem gleichen Eintrag in der Ausgangssprache. Die Abschnitte sind getrennt, damit die Navigation einfacher ist.

Klicken Sie auf einen Übersetzungseintrag, um ihn zu bearbeiten. Bei Bedarf können Sie Text zwischen den beiden Spalten markieren, kopieren und einfügen.

### Wichtig! <!-- anchor: important -->

-   **Behalten Sie erforderliche Sonderzeichen und Elemente wie `{variables}`, `\\n`, Satzzeichen und andere Formatierungsmarkierungen unverändert bei.** Audio-SWARM kann diese Elemente verwenden; sie dürfen nicht versehentlich entfernt werden.

#### Sie können Einträge unübersetzt lassen und später zu ihnen zurückkehren, indem Sie auf die Schaltfläche „Speichern“ klicken.

### Übersetzungsprojekte <!-- anchor: translation-projects -->

Die Projektliste enthält die Sprachen, die Sie erstellt haben oder gerade bearbeiten.

![Übersetzungsprojekte](images/translation-project.jpg "align=center caption=alt")

Wenn Sie an mehreren Übersetzungen arbeiten, wählen Sie das gewünschte Projekt aus der Projektliste aus. Sie können zwischen Projekten wechseln, ohne jedes Mal eine neue Übersetzung zu erstellen.

Ihre Übersetzungen werden in den jeweiligen Sprachdateien gespeichert, sodass jedes Projekt getrennt bleibt.

### Die drei Schaltflächen am unteren Rand <!-- anchor: the-three-buttons-at-the-bottom -->

**Neue Übersetzung**

Erstellt ein neues Übersetzungsprojekt. Wählen Sie die Ausgangssprache unter **Übersetzen aus:** und die Zielsprache unter **Übersetzen nach:** aus. Die Zieldatei wird aus der Quelldatei erstellt und als Übersetzungsprojekt registriert.

**Übersetzung speichern**

Speichert Ihre aktuelle Übersetzung in ihrer Sprachdatei. Sie können Ihre Arbeit jederzeit speichern, auch wenn die Übersetzung noch unvollständig ist.

Es wird empfohlen, während des Übersetzens regelmäßig zu speichern.

**GUI neu laden**

Lädt die Audio-SWARM-Benutzeroberfläche mit der Sprache des **aktuell ausgewählten** Übersetzungsprojekts neu.

Diese Schaltfläche ist beim Übersetzen besonders nützlich, da Sie Ihre Arbeit direkt in der Anwendung prüfen können, statt sich nur auf den Text im Editor zu verlassen.

Zum Beispiel:

1.  Übersetzen Sie mehrere Einträge.
2.  Klicken Sie auf **Übersetzung speichern**.
3.  Klicken Sie auf **GUI neu laden**.
4.  Audio-SWARM stellt die Benutzeroberfläche auf die Sprache um, die Sie gerade übersetzen.
5.  Prüfen Sie Menüs, Schaltflächen, Registerkarten, Beschriftungen und andere Elemente der Benutzeroberfläche im tatsächlichen Anwendungskontext.

Dies ist eine Live-Vorschau Ihrer Übersetzung in Audio-SWARM. So erkennen Sie Formulierungen, die zu lang, unklar, falsch oder für die Benutzeroberfläche ungeeignet sind.

**Wichtig:** GUI neu laden ändert die aktuell in Audio-SWARM angezeigte Sprache. Wenn Ihre Übersetzung unvollständig ist, können nicht übersetzte Einträge weiterhin in der Ausgangssprache erscheinen. Das ist normal und ermöglicht es Ihnen, die Anwendung während der Übersetzung weiter zu verwenden. **Löschen Sie keine Einträge, bevor Sie auf „Speichern“ geklickt haben!** Andernfalls fehlen Teile der Benutzeroberfläche, wenn Sie die GUI in der Sprache Ihrer Übersetzung neu laden.

Über den Sprachauswahl-/Neulade-Mechanismus neben **Theme** können Sie zu einer anderen Sprache zurückkehren.

### Tipps für Übersetzer <!-- anchor: tips-for-translators -->

-   Sie müssen nicht alles in einer Sitzung übersetzen.
-   Speichern Sie Ihre Arbeit regelmäßig.
-   Verwenden Sie GUI neu laden, um Ihre Übersetzungen im Kontext zu prüfen.
-   Bevorzugen Sie klare, natürliche und prägnante Formulierungen, die für Softwareoberflächen geeignet sind.
-   Vermeiden Sie unnötig lange Übersetzungen für Schaltflächen, Registerkarten und Beschriftungen.
-   Ändern Sie Variablen, Formatierungsmarkierungen oder Sonderzeichen nur, wenn Sie sicher sind, dass dies beabsichtigt ist.
-   Wenn eine Übersetzung in der Anwendung seltsam aussieht, kehren Sie zum Editor zurück, korrigieren Sie sie, speichern Sie sie und laden Sie die GUI erneut.

## [Übersetzung einreichen](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

Wenn Sie Ihre Übersetzung zu Audio-SWARM beitragen möchten, können Sie mir Ihre übersetzte Sprachdatei senden.

1.  **Übersetzungsdatei suchen.** Öffnen Sie den Installationsordner von Audio-SWARM und suchen Sie den Ordner **`languages`** (neben `main.py` und dem Audio-SWARM-Launcher). Öffnen Sie ihn und suchen Sie die Datei mit dem **zweistelligen Sprachcode der übersetzten Sprache** (z. B. `fr` für Französisch, `de` für Deutsch, `ja` für Japanisch). Je nach Betriebssystemeinstellungen wird die Dateiendung `.json` möglicherweise nicht angezeigt.
2.  Besuchen Sie die [**GitHub-Diskussionsseite von Audio-SWARM**](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3.  Öffnen Sie die Diskussion zum Einreichen von Übersetzungen und hängen Sie Ihre Datei an Ihren Kommentar an.

Sie müssen weder den Quellcode ändern noch einen Pull Request einreichen.

Wenn Sie Ihre echte Identität nicht preisgeben möchten, können Sie gerne ein pseudonymes GitHub-Konto verwenden.

Alle Beiträge sind willkommen. Vielen Dank, dass Sie dazu beitragen, Audio-SWARM für mehr Menschen verfügbar zu machen!

Vielen Dank, dass Sie dazu beitragen, Audio-SWARM für mehr Menschen verfügbar zu machen.

## Hilfedatei übersetzen <!-- anchor: translate-the-help-file -->

**Kopieren Sie die englische Datei aus dem Ordner `help`**, übersetzen Sie den Fließtext und die Überschriften und speichern Sie sie unter dem richtigen Sprachcode. Behalten Sie die HTML-Ankerkommentare der Hilfe und die Ziele des Inhaltsverzeichnisses unverändert bei, damit die Abschnittslinks weiterhin funktionieren. Speichern Sie die Datei als UTF-8!

Übersetzen Sie keine Dateinamen, Codebeispiele, Einstellungskennungen oder Ordnernamen, wenn diese mit der tatsächlichen Anwendung übereinstimmen müssen. Stimmen Sie die Übersetzung mit der englischen Masterdatei ab und melden Sie unklare Formulierungen oder veraltetes Verhalten. Wenn eine sprachspezifische Hilfe- oder Infodatei fehlt, verwendet Audio-SWARM das entsprechende englische Dokument.

# Audio-SWARM Help

-   [Inhoudsopgave](#contents)

**Audio-SWARM**: Generator voor audiogolfvormen en albumhoezen.

Audio-SWARM maakt golfvormillustraties en andere audiovisualisaties, verwerkt illustraties in batches en kan afbeeldingen toevoegen aan ondersteunde audio- en videobestanden.

-   **🎨 Golfvormmaker** maakt conventionele golfvormbalken of lineaire sinusgolven.
-   **🔵 Circulaire golfvorm** maakt cirkelvormige golfvormbalken, radiale spectra, minimalistische cirkellijnen en cirkelvormige sinusgolven.
-   **🖼️ Albumhoezen koppelen** koppelt bestaande afbeeldingen aan audiobestanden en sluit afbeeldingen in waar dit wordt ondersteund.
-   **🎬 Videoposter** koppelt afbeeldingen aan videobestanden en voegt posterafbeeldingen toe aan ondersteunde videocontainers.

De werkruimte **📤 Uitvoerformaat** beheert afbeeldingsformaten, transparantie, effen achtergronden en achtergrondafbeeldingen. Audio-SWARM kan rasterafbeeldingen en schaalbare vectorillustraties exporteren. Met **Alleen afbeeldingen genereren, niet insluiten** worden alleen afbeeldingsbestanden gemaakt en wordt het insluiten van albumhoezen in audio overgeslagen.

De gegenereerde illustraties zijn geschikt voor albumhoezen, ingelijste golfvormkunst, wanddecoratie en grootformaatdrukwerk. De maximale afmetingen zijn afhankelijk van de werkruimte en modus: Golfvormmaker en de afbeeldingsschalers ondersteunen afmetingen tot 12.000 pixels; circulaire illustraties ondersteunen maximaal 12.000 × 12.000 pixels.

## Inhoud <!-- anchor: contents -->

- [1. Wat is Audio-SWARM?](#what-is-swarm)
  ├── [Afbeeldingsuitvoer](#image-output)
  └── [Albumhoezen insluiten en audio behouden](#embedding-artwork-and-preserving-audio)
- [2. Snel starten](#quick-start)
  ├── [Over schuifregelaars](#about-sliders)
  └── [Waarschuwing voor Vertical Flow](#warning-about-vertical-flow)
- [3. De interface begrijpen](#interface)
  └── [Werkruimte Uitvoerformaat](#output-format-workspace)
- [4. Golfvormmaker](#sound-wave-maker)
  ├── [Canvas & resolutie](#canvas-resolution)
  ├── [Golfvormstijl](#waveform-style)
  ├── [Sinusvormig](#sinusoidal)
  ├── [Kleuren](#colors)
  └── [Uitvoerformaat](#output-format)
- [5. Circulaire golfvorm](#circular-waveform)
  ├── [Gedeelde instellingen](#shared-settings)
  ├── [Modus: circulaire golfvorm](#mode-circular-waveform)
  ├── [Modus: radiaal spectrum](#mode-radial-spectrum)
  ├── [Modus: minimalistische circulaire golfvorm](#mode-minimal-circular-waveform)
  ├── [Modus: sinusgolf](#mode-sinusoidal-wave)
  └── [Gedeelde kleuren en uitvoerinstellingen](#shared-colors-and-output-settings)
- [6. Albumhoezen koppelen](#bulk-artwork-linker)
  ├── [Afbeeldingen schalen](#image-resizing)
  └── [Audio-uitvoer](#audio-output)
- [7. Videoposter](#video-poster)
  ├── [Afbeeldingen schalen](#image-resizing-1)
  └── [Video-uitvoer](#video-output)
- [8. Batchverwerking en uitvoermappen](#batch-output)
- [9. Resolutie en prestaties](#resolution-performance)
- [10. Naslag: kleuren en geometrie](#colors-geometry)
- [11. Opdrachtregelinterface](#command-line)
- [12. Problemen oplossen](#troubleshooting)
- [13. Talen en bijdragen](#languages-contributions)
- [14. De vertaaltool van Audio-SWARM](#translation-tool)
  ├── [Een vertaling maken](#creating-a-translation)
  ├── [Vertaalinterface](#translation-interface)
  ├── [Belangrijk!](#important)
  ├── [Vertaalprojecten](#translation-projects)
  ├── [De drie knoppen onderaan](#the-three-buttons-at-the-bottom)
  └── [Tips voor vertalers](#tips-for-translators)
- [15. Je vertaling indienen](#submit-translation)
- [Het Help-bestand vertalen](#translate-the-help-file)

## 1. Wat is Audio-SWARM? <!-- anchor: what-is-swarm -->

**Audio-SWARM** maakt visuele illustraties van audiobestanden en kan afbeeldingen toevoegen aan ondersteunde audio- en videoformaten. De belangrijkste werkruimten zijn:

-   **🎨 Golfvormmaker** maakt conventionele golfvormbalken of een sinusgolf. Je kunt verticale of horizontale kleurverlopen, balkgeometrie, kleuren, verlopen en resolutie instellen.
-   **🔵 Circulaire golfvorm** maakt cirkelvormige golfvormbalken, visualisaties van radiale spectra, minimalistische cirkellijnen en sinusgolven die rond een ring zijn geplaatst.
-   **📤 Uitvoerformaat** beheert afbeeldingsformaten, transparantie, effen achtergronden en achtergrondafbeeldingen voor golfvormillustraties.
-   **🖼️ Albumhoezen koppelen** koppelt bestaande afbeeldingen aan audiobestanden in de geselecteerde map en sluit albumhoezen in wanneer het audioformaat dit ondersteunt. Bestanden worden gekoppeld op basis van de gesorteerde bestandsnamen.
-   **🎬 Videoposter** koppelt afbeeldingen aan videobestanden en voegt de afbeelding als posterillustratie toe wanneer de videocontainer dit ondersteunt.
-   **📘 Help / Info / Vertaling** bevat de documentatie, toepassingsinformatie en de vertaaltool (jawel, er zit dus ook een vertaaltool in 😁).

### Afbeeldingsuitvoer <!-- anchor: image-output -->

Golfvormmaker en Circulaire golfvorm ondersteunen **PNG, JPG, WEBP, SVG en PDF**. SVG en PDF zijn vectorformaten en blijven schaalbaar. PNG ondersteunt transparantie. JPG ondersteunt geen transparantie; als je JPG selecteert, wordt de transparantieoptie automatisch uitgeschakeld. WEBP, SVG en PDF worden niet rechtstreeks als albumhoes in audio ingesloten. Wanneer je met een van deze formaten ook albumhoezen wilt insluiten, gebruikt Audio-SWARM een PNG-kopie voor de ingesloten afbeelding en behoudt het gekozen formaat voor de losse afbeelding.

### Albumhoezen insluiten en audio behouden <!-- anchor: embedding-artwork-and-preserving-audio -->

Wanneer dit wordt ondersteund, sluit Audio-SWARM afbeeldingen in een nieuwe uitvoerkopie van audiobestanden in: **MP3, OGG/OGA, FLAC, M4A en AIFF/AIF**. Voor het insluiten van afbeeldingen in OGG/OGA en AIFF/AIF is het optionele Python-pakket `mutagen` vereist. WAV slaat in deze werkwijze geen ingesloten albumhoezen op; daarom worden het audiobestand en de afbeelding naast elkaar opgeslagen.

**Ruwe AAC wordt apart verwerkt:** Audio-SWARM plaatst de oorspronkelijke AAC-audiostream in een M4A-container en maakt een bestand dat eindigt op `_with_art.m4a`. De audiostream zelf wordt niet opnieuw gecodeerd of geresampled.

Audio-SWARM wijzigt het bron-audiobestand niet. Wanneer het een uitvoeraudiobestand met ingesloten afbeelding maakt, kopieert het de oorspronkelijke gecodeerde audiostream zonder opnieuw te coderen of te resamplen. Er kan een tijdelijke analysekopie worden gebruikt om de golfvorm te berekenen. Deze kopie wordt daarna verwijderd en wordt niet gebruikt als opgeslagen audio-uitvoer.

## 2. Snel starten <!-- anchor: quick-start -->

1. **Kies je invoer.** Selecteer in **🎨 Golfvormmaker** of **🔵 Circulaire golfvorm** één ondersteund audiobestand of een map voor batchverwerking. Gebruik Bladeren of sleep een ondersteund bestand of een map naar het Audio-SWARM-venster.
   - **🖼️ Albumhoezen koppelen** vereist een map met audiobestanden en afbeeldingen van albumhoezen.
   - **🎬 Videoposter** vereist een map met videobestanden en bijbehorende posterafbeeldingen.
2. **Selecteer de werkruimte** voor de taak: Golfvormmaker, Circulaire golfvorm, Uitvoerformaat, Albumhoezen koppelen of Videoposter.
3. Pas de instellingen aan. Gebruik de standaardwaarden als je niet weet waar je moet beginnen. Golfvormmaker en Circulaire golfvorm gebruiken standaard PNG-uitvoer. Gebruik **📤 Uitvoerformaat** om een ander formaat te kiezen of een achtergrond in te stellen.
4. Klik op de knop voor genereren of verwerken. Houd de status, voortgangsbalk en het logboek onderaan in de gaten. Een bestand of map neerzetten selecteert alleen de invoer; het starten geen verwerking.
5. Controleer na afloop de uitvoermap die in het logboek of de voltooiingsmelding wordt vermeld.

Golfvormmaker en Circulaire golfvorm verwerken mappen recursief en behouden de structuur van de bron-submappen in de uitvoer. Albumhoezen koppelen en Videoposter koppelen bestanden in de geselecteerde map op basis van afzonderlijk gesorteerde bestandslijsten. Ze raden niet welke afbeelding bij welk bestand hoort. Zorg er dus voor dat de alfabetische volgorde de gewenste koppelingen oplevert.

### Over schuifregelaars <!-- anchor: about-sliders -->

![Schuifregelaars kunnen zeer nauwkeurig worden ingesteld door naast de schuifknop te klikken](images/beside-cursor.png "align=center caption=alt")

Kies de gewenste waarde en stel deze nauwkeuriger af door naast de schuifknop te klikken.

### Waarschuwing voor Vertical Flow <!-- anchor: warning-about-vertical-flow -->

![Waarschuwing Vertical Flow](images/warning-vertical-flow.png "align=center caption=alt")

Bij **🎨 Golfvormmaker → Golfvormstijl → Verticaal (kleur verandert met hoogte)** kan de verwerking veel langer duren dan bij andere opties, vooral bij een meerkleurig verloop. Het logboek wordt mogelijk langzaam bijgewerkt terwijl de afbeelding wordt gerenderd. Grote afbeeldingen en grote batches kosten meer tijd. Wacht tot de bewerking is voltooid voordat je de toepassing sluit. Een kop koffie halen is in de tussentijd toegestaan.

## 3. De interface begrijpen <!-- anchor: interface -->

Audio-SWARM is in het linkerpaneel ingedeeld in werkruimten:

-   **🎨 Golfvormmaker:** lineaire golfvormbalken of een lineaire sinusgolf.
-   **🔵 Circulaire golfvorm:** circulaire golfvorm, radiaal spectrum, minimalistische circulaire golfvorm of circulaire sinusgolf.
-   **📤 Uitvoerformaat:** afbeeldingsformaat, transparantie, effen achtergrondkleur en opties voor achtergrondafbeeldingen.
-   **🖼️ Albumhoezen koppelen:** koppelt afbeeldingsbestanden aan audiobestanden in een map.
-   **🎬 Videoposter:** koppelt afbeeldingsbestanden aan videobestanden in een map.
-   **📘 Help / Info / Vertaling:** documentatie, toepassingsinformatie en vertaaltools.

Het selectievakje **Alleen afbeeldingen genereren, niet insluiten** in de zijbalk zorgt ervoor dat Golfvormmaker en Circulaire golfvorm afbeeldingsbestanden maken zonder afbeeldingen in audiobestanden in te sluiten.

### Werkruimte Uitvoerformaat <!-- anchor: output-format-workspace -->

-   **Uitvoerafbeeldingsformaat:** kies PNG, JPG, WEBP, SVG of PDF. SVG en PDF blijven schaalbare vectorformaten.
-   **Transparantie:** beschikbaar voor formaten die dit ondersteunen. JPG schakelt transparantie automatisch uit.
-   **Achtergrondkleur kiezen:** selecteert een effen achtergrondkleur. De kleurknop is vergrendeld zolang transparantie is ingeschakeld.
-   **Achtergrondafbeelding kiezen:** selecteert een afbeelding die achter de golfvorm wordt geplaatst. Een achtergrondafbeelding kan met elk uitvoerformaat worden gebruikt. Voor de verwerking wordt een werkkopie van de achtergrondafbeelding geschaald, zodat de langste zijde niet groter is dan 6.000 pixels. Dit verkleint de uiteindelijke afmetingen van de illustratie niet.
-   **Vullen (bijsnijden):** vult het canvas met de achtergrondafbeelding en snijdt deze zo nodig bij.
-   **Tegels (patroon):** herhaalt de achtergrondafbeelding over het canvas.
  Stel het aantal kolommen, de tussenruimte en de dekking in. **Rijen exact passend maken** past het patroon aan zodat de beschikbare rijen zonder marges worden gevuld. Als deze optie uitstaat, blijven de afbeeldingsverhoudingen behouden en kunnen marges overblijven.
-   **Afbeeldingen bewaren naast audio met ingesloten artwork:** standaard ingeschakeld. Als deze optie is ingeschakeld, blijft de losse afbeelding op volledige resolutie behouden nadat de albumhoes succesvol in audio is ingesloten. Als de optie is uitgeschakeld, wordt de losse afbeelding na succesvol insluiten verwijderd. Als het insluiten mislukt, blijft de losse afbeelding behouden.

Andere interface-elementen:

-   **Invoerpad en Bladeren:** selecteer een bestand of map voor de actieve werkruimte.
-   **Slepen en neerzetten:** sleep een ondersteund audiobestand of een map naar de toepassing om deze te selecteren. In **📤 Uitvoerformaat** kun je een afbeelding neerzetten om deze als achtergrondafbeelding te selecteren. Er kunnen geen andere items worden neergezet.
-   **Taalselectie:** wijzigt de interfacetaal en laadt het bijbehorende Help-document als dat beschikbaar is. Als een vertaalde Help ontbreekt, gebruikt Audio-SWARM de Engelse versie.
-   **Voortgangsbalk en statusregel:** tonen de huidige bewerking en de voortgang.
-   **Logboek:** registreert gevonden bestanden, gemaakte uitvoerbestanden, waarschuwingen en fouten.
-   **Annuleren:** vraagt om een actieve batch te stoppen. Een bestand dat al wordt gerenderd of gecodeerd, moet mogelijk eerst de huidige stap voltooien voordat annuleren effect heeft.

Sommige instellingen worden gedeeld. Vooral kleuren, verlooprichting, uitvoerformaat, transparantie en achtergrondinstellingen gelden voor Golfvormmaker en Circulaire golfvorm. De golfvormgeometrie die in Golfvormmaker is geselecteerd, beïnvloedt ook de circulaire balkmodi. Wijzig de gedeelde instellingen, ga terug naar de werkruimte die je wilt renderen en start daar de generatie.

Sommige pagina's zijn hoger dan het venster. Gebruik de verticale schuifbalk of het muiswiel om de bedieningselementen lager op de pagina te bereiken.

## 4. Golfvormmaker <!-- anchor: sound-wave-maker -->

![Voorbeeld van een golfvorm met een verticaal kleurverloop](images/sound-wave-maker.png "align=center caption=alt")

Golfvormmaker maakt een afbeelding van elk ondersteund audiobestand. De subtabbladen groeperen de bedieningselementen op functie.

Bij mapverwerking worden uitvoerbestanden geplaatst in `Waveform_Outputs`, met daaronder dezelfde structuur als de bron-submappen. Als **Alleen afbeeldingen genereren, niet insluiten** is ingeschakeld, worden afbeeldingen in `Images_only` geplaatst. Bij één invoerbestand wordt de uitvoer naast het bronbestand geplaatst.

### Canvas & resolutie <!-- anchor: canvas-resolution -->

-   **Canvaspresets:** kies een vooraf ingestelde canvasgrootte en beeldverhouding. De geselecteerde preset stelt de breedte en hoogte in.
-   **Canvasbreedte / Canvashoogte:** stelt de afbeeldingsafmetingen in van 10 tot 12.000 pixels.
-   **Aantal balken:** bepaalt het aantal balken, van 20 tot 650. Minder balken geven een eenvoudigere, minder dichte golfvorm; meer balken maken de golfvorm dichter en kunnen de verwerking vertragen.
-   **Resolutie van verloopsegmenten:** bepaalt het aantal kleursegmenten waarmee verlopen worden gerenderd, van 5 tot 200. Meer segmenten kunnen vloeiendere overgangen opleveren, maar kunnen de verwerking vertragen, vooral bij Vertical Flow.
-   **Afdrukresolutie (DPI):** stelt de metadata voor afdrukresolutie in. Dit verandert de pixelafmetingen niet. Bij dezelfde pixelafmetingen komt een hogere DPI overeen met een kleinere fysieke afdruk.

### Golfvormstijl <!-- anchor: waveform-style -->

**Verlooprichting**

-   **Verticaal (kleur verandert met hoogte)** verdeelt verloopkleuren over de hoogte van elke balk.
-   **Horizontaal (kleur verandert van links naar rechts)** verdeelt kleuren van links naar rechts over de golfvorm.

**Geometrie van de golfvorm**

-   **Klassieke balken (platte bovenkant):** rechthoekige balken met platte uiteinden.
-   **Afgeronde capsules:** balken met afgeronde uiteinden.
-   **Lollyvorm:** smalle stelen met een ronde top bij elke piek.
-   **Scherpe pieken:** balken die taps toelopen naar puntige pieken.
-   **Pijlspeer (smalle steel met punt):** balken met pijlvormige uiteinden.

Elke balk vertegenwoordigt de amplitude van het audiosignaal gedurende een kort interval. De hoogte weerspiegelt het signaalniveau; de geometrie-instelling bepaalt hoe de piek van de balk wordt getekend.

### Sinusvormig <!-- anchor: sinusoidal -->

Als je het subtabblad **Sinusvormig** selecteert, worden de conventionele balken vervangen door een doorlopende oscillerende golf. Dezelfde instellingen zijn beschikbaar voor lineaire en circulaire sinusmodi. Voor de circulaire modus komen daar instellingen voor de ringstraal bij.

-   **Oscillatiecycli:** stelt het aantal volledige golfcycli langs de lijn in. Het beschikbare bereik is 1 tot 1.000.
-   **Amplitude:** bepaalt de grootte van de oscillaties binnen het beschikbare tekengebied.
-   **Compressie:** verandert hoe de cycli over de lijn worden verdeeld.
  Positieve waarden concentreren cycli richting het midden; negatieve waarden concentreren ze richting de uiteinden; nul verdeelt ze gelijkmatig.
-   **Golfvorm:** kiest **Sinus**, **Driehoek**, **Zaagtand** of **Blokgolf**.
-   **Afronding van pieken:** verandert het karakter van de pieken. Bij een sinusgolf maken lagere waarden de vorm puntiger en hogere waarden ronder. Bij andere golfvormen past deze instelling het harmonische karakter aan.
-   **Omhullende:** bepaalt hoe de amplitude van de golf over de lengte varieert:
    -   **Audio volgen:** volgt het amplitudeverloop van de audio.
    -   **Zacht:** maakt de door audio gestuurde amplitudeveranderingen vloeiender.
    -   **Scherp:** vergroot het contrast tussen stillere en luidere delen van de audio.
    -   **Klok:** past een door audio gestuurd profiel toe dat naar het midden is gewogen.
    -   **Randen:** past een door audio gestuurd profiel toe dat naar de uiteinden is gewogen.
    -   **Infaden:** past een door audio gestuurd profiel toe dat vanaf het begin geleidelijk toeneemt.
    -   **Uitfaden:** past een door audio gestuurd profiel toe dat naar het einde toe afneemt.
    -   **Vlak:** produceert een constante amplitude en gebruikt het audiosignaal niet. Dit geeft een zuivere, gelijkmatige golf en is handig om de andere sinusinstellingen te controleren.
-   **Lijndikte:** bepaalt de dikte van de gerenderde lijn.

De lineaire sinusmodus gebruikt de canvasafmetingen, kleuren, verloopinstellingen en opties van Uitvoerformaat van Golfvormmaker. Wanneer het subtabblad Sinusvormig actief is, wordt de sinusgolf gerenderd in plaats van de conventionele balken.

### Kleuren <!-- anchor: colors -->

Met het subtabblad Kleuren kun je een kleurverloop maken of één effen kleur gebruiken.

-   **Kleurknooppunten:** elke knop Kleur vertegenwoordigt een kleurstop. Klik erop om de kleurkiezer te openen. De voorbeeldbalk toont hoe de geselecteerde kleuren in elkaar overlopen.
-   **Kleurknooppunt toevoegen:** voegt een extra kleurstop toe. Er worden maximaal 24 knooppunten ondersteund.
-   **Laatste knooppunt verwijderen:** verwijdert een kleurstop. In de verloopmodus blijven minimaal twee knooppunten behouden.
-   **Verlooprichting omkeren:** keert de volgorde van de verloopkleuren om.
-   **Effen kleur:** gebruikt één geselecteerde kleur voor de hele golfvorm, zonder verloopsegmenten te berekenen. Dit is sneller, vooral bij Vertical Flow. Het omkeren van de verlooprichting en de verwerking van verloopsegmenten zijn in deze modus uitgeschakeld.

### Uitvoerformaat <!-- anchor: output-format -->

Gebruik de afzonderlijke werkruimte **📤 Uitvoerformaat** om PNG, JPG, WEBP, SVG of PDF te kiezen, transparantie in te stellen en een effen achtergrondkleur of achtergrondafbeelding te selecteren. Zie de beschrijving van Uitvoerformaat in het gedeelte over de interface en de gedeelde instellingen bij Circulaire golfvorm.

## 5. Circulaire golfvorm <!-- anchor: circular-waveform -->

![Circulaire golfvorm naar buiten --- Geometriestijl Afgeronde capsules](images/circular-waveform.png "align=center caption=alt")

Circulaire golfvorm maakt circulaire visualisaties van audiobestanden. Selecteer een van de beschikbare modi.

### Gedeelde instellingen <!-- anchor: shared-settings -->

-   **Uitvoerformaat (vierkante pixels):** stelt de afmetingen van de vierkante afbeelding in, van 256 tot 12.000 pixels per zijde.
-   **Rotatie (graden):** draait de gegenereerde illustratie van 0° tot 359°.

### Modus: circulaire golfvorm <!-- anchor: mode-circular-waveform -->

Toont golfvormbalken die rond een cirkel zijn geplaatst.

-   **Binnenradius:** bepaalt de grootte van de lege ruimte in het midden.
-   **Naar buiten / Naar binnen:** bepaalt of balken vanaf de cirkelvormige basislijn naar buiten, naar het midden of in beide richtingen uitsteken. Er blijft altijd minstens één richting geselecteerd.
-   **Golfvormgeometrie:** gebruikt de geometrie die is geselecteerd in Golfvormmaker → Golfvormstijl.

### Modus: radiaal spectrum <!-- anchor: mode-radial-spectrum -->

Toont de frequentie-energie van audio als radiale balken rond een cirkel.

-   **Binnenradius:** bepaalt de grootte van de centrale opening.
-   **Frequentiebanden:** bepaalt het aantal frequentiebanden rond de cirkel.
-   **Gevoeligheid:** bepaalt de visuele sterkte van de spectrumbalken.
-   **Naar buiten / Naar binnen:** bepaalt in welke richting de balken uitsteken.

### Modus: minimalistische circulaire golfvorm <!-- anchor: mode-minimal-circular-waveform -->

Tekent een doorlopende lijn rond een cirkel in plaats van afzonderlijke balken.

-   **Basisstraal:** bepaalt de basisstraal van de cirkellijn.
-   **Golfamplitude:** bepaalt hoe ver de lijn van de basisstraal afwijkt.
-   **Lijndikte:** bepaalt de dikte van de lijn.

Deze modus gebruikt de geometriekeuze voor de golfvorm of de richtingsinstellingen Naar binnen/Naar buiten niet.

### Modus: sinusgolf <!-- anchor: mode-sinusoidal-wave -->

Tekent een doorlopende sinusgolf rond een ring. De modus gebruikt dezelfde instellingen **Oscillatiecycli**, **Amplitude**, **Compressie**, **Golfvorm**, **Afronding van pieken**, **Omhullende** en **Lijndikte** als beschreven in het gedeelte Golfvormmaker → Sinusvormig.

-   **Binnenradius:** stelt de binnenrand van de ring in.
-   **Buitenradius:** stelt de buitenrand van de ring in.

De sinusgolf gebruikt de afmetingen en rotatie van het circulaire canvas, de kleuren, verloopinstellingen en opties van Uitvoerformaat.

### Gedeelde kleuren en uitvoerinstellingen <!-- anchor: shared-colors-and-output-settings -->

Circulaire golfvorm deelt de kleurknooppunten, verlooprichting, uitvoerformaat, transparantie, achtergrondinstellingen, DPI en voorkeur voor het insluiten van albumhoezen met Golfvormmaker. De instellingen Verticaal en Horizontaal in Golfvormmaker → Golfvormstijl bepalen ook hoe verloopkleuren op circulaire illustraties worden toegepast.

Bij mapverwerking worden uitvoerbestanden geplaatst in `Circular_Waveform_Outputs`, met daaronder dezelfde structuur als de bron-submappen. Als **Alleen afbeeldingen genereren, niet insluiten** is ingeschakeld, worden afbeeldingen in `Images_only` geplaatst. De verschillende circulaire modi gebruiken verschillende achtervoegsels in de bestandsnamen.

## 6. Albumhoezen koppelen <!-- anchor: bulk-artwork-linker -->

Albumhoezen koppelen verbindt ondersteunde audiobestanden (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) met afbeeldingen in **PNG, JPG of JPEG** in de geselecteerde map.

De namenlijsten van audio- en afbeeldingsbestanden worden afzonderlijk gesorteerd. Daarna worden bestanden gekoppeld op basis van hun positie in die lijsten. Hernoem bestanden zo nodig voordat je begint, zodat de alfabetische volgorde overeenkomt met de gewenste koppelingen. De tool scant alleen het hoogste niveau van de geselecteerde map, niet de submappen. Als het aantal audio- en afbeeldingsbestanden verschilt, worden alleen de beschikbare volledige paren verwerkt en wordt een waarschuwing geregistreerd.

### Afbeeldingen schalen <!-- anchor: image-resizing -->

De optionele afbeeldingsschaler kan een preset of aangepaste breedte en hoogte van 10 tot 12.000 pixels gebruiken. Als behoud van de beeldverhouding is ingeschakeld, wordt de afbeelding passend gemaakt binnen het doelcanvas en kan opvulling worden toegevoegd. Als behoud van de beeldverhouding is uitgeschakeld, wordt de afbeelding uitgerekt tot de exacte doelafmetingen. Voor het schalen is Pillow vereist. Als Pillow niet beschikbaar is, wordt de oorspronkelijke afbeelding gebruikt.

### Audio-uitvoer <!-- anchor: audio-output -->

Wanneer insluiten wordt ondersteund, worden MP3-, OGG/OGA-, FLAC-, M4A- en AIFF/AIF-uitvoerbestanden als nieuwe bestanden opgeslagen met `_with_art` in de naam. Ruwe AAC-invoer wordt in een M4A-container geplaatst met behoud van de ongewijzigde AAC-audiostream. WAV slaat in deze werkwijze geen ingesloten albumhoezen op; daarom worden audio en afbeelding naast elkaar opgeslagen. Voor het insluiten van afbeeldingen in OGG/OGA en AIFF/AIF is Mutagen vereist.

**Audio-SWARM codeert de oorspronkelijke audiostream nooit opnieuw, verwerkt deze niet opnieuw, transformeert deze niet en wijzigt deze op geen enkele andere manier.** De audio-uitvoer is een directe kopie van de oorspronkelijke audiogegevens, waaraan de afbeelding afzonderlijk wordt toegevoegd wanneer insluiten wordt ondersteund. Er gaat geen audiokwaliteit verloren door opnieuw coderen, omdat opnieuw coderen niet plaatsvindt.

De resultaten worden geplaatst in `Merged_Tracks_Outputs`.

## 7. Videoposter <!-- anchor: video-poster -->

Videoposter koppelt videobestanden aan bijbehorende afbeeldingsbestanden en voegt de afbeelding als posterillustratie aan de video toe.

Ondersteunde videocontainers zijn **MP4, M4V, MOV en MKV**. Ondersteunde afbeeldingen zijn PNG, JPG en JPEG. De tool koppelt de afzonderlijk gesorteerde video- en afbeeldingsbestanden op basis van hun positie. Hernoem bestanden zo nodig zodat de alfabetische volgorde overeenkomt met de gewenste koppelingen. Alleen het hoogste niveau van de geselecteerde map wordt verwerkt; submappen worden niet doorzocht. Als de twee lijsten een verschillend aantal bestanden bevatten, worden alleen de beschikbare volledige paren verwerkt en wordt een waarschuwing geregistreerd.

### Afbeeldingen schalen <!-- anchor: image-resizing-1 -->

De optionele afbeeldingsschaler gebruikt dezelfde preset- en aangepaste afmetingen als Albumhoezen koppelen. Breedte en hoogte kunnen worden ingesteld van 10 tot 12.000 pixels. Als behoud van de beeldverhouding is ingeschakeld, wordt de afbeelding passend gemaakt binnen het doelcanvas; anders wordt deze uitgerekt tot de exacte afmetingen.

### Video-uitvoer <!-- anchor: video-output -->

De resultaten worden geplaatst in `Video_Poster_Outputs`. De video- en audiostreams worden gekopieerd zonder opnieuw te coderen; de posterafbeelding wordt aan de uitvoercontainer toegevoegd.

## 8. Batchverwerking en uitvoermappen <!-- anchor: batch-output -->

Golfvormmaker en Circulaire golfvorm verwerken mappen recursief. Hun uitvoermappen behouden de structuur van de bron-submappen, zodat bestanden met dezelfde naam in verschillende bronmappen elkaar niet overschrijven. Albumhoezen koppelen en Videoposter verwerken alleen het hoogste niveau van de geselecteerde map.

-   Golfvormmaker: `Waveform_Outputs`
-   Circulaire golfvorm: `Circular_Waveform_Outputs`
-   Albumhoezen koppelen: `Merged_Tracks_Outputs`
-   Videoposter: `Video_Poster_Outputs`
-   Alleen afbeeldingen genereren: `Images_only`

Bij één audiobestand in Golfvormmaker of Circulaire golfvorm wordt de uitvoer naast het bronbestand geplaatst. Controleer vóór een grote batch de geselecteerde map en de uitvoerlocatie. Als je dezelfde taak opnieuw uitvoert, kan een bestaande uitvoer met dezelfde naam worden vervangen. Maak back-ups van belangrijke bestanden en plaats geen niet-gerelateerde invoerbestanden in automatisch aangemaakte uitvoermappen.

## 9. Resolutie en prestaties <!-- anchor: resolution-performance -->

De canvasbreedte en -hoogte bepalen de afmetingen van de afbeelding in pixels. Golfvormmaker en de afbeeldingsschalers ondersteunen afmetingen van 10 tot 12.000 pixels. Circulaire illustraties gebruiken een vierkant canvas van 256 tot 12.000 pixels per zijde. DPI beheert de metadata voor afdrukresolutie en verandert de pixelafmetingen niet.

Grotere afbeeldingen vereisen meer geheugen en verwerkingstijd en leveren grotere bestanden op. Een hoger aantal balken produceert meer balken en kan elke balk smaller maken. De resolutie van verloopsegmenten bepaalt het aantal afzonderlijke kleurstappen dat wordt gebruikt bij verloopstijlen met segmenten. Meer segmenten kunnen vloeiendere overgangen opleveren, maar de verwerking kan langer duren.

Effen kleur vermijdt de verwerking van verloopsegmenten. Gebruik voor een eerste test een gematigde afbeeldingsgrootte en een klein aantal invoerbestanden voordat je een zeer grote batch rendert.

## 10. Naslag: kleuren en geometrie <!-- anchor: colors-geometry -->

-   **Klassieke balken / rechthoek:** conventionele balken met platte uiteinden.
-   **Afgeronde capsules:** balken met afgeronde uiteinden.
-   **Lollyvorm:** een smalle steel met een ronde top bij de piek.
-   **Scherpe pieken:** balken die taps toelopen naar puntige driehoekige pieken.
-   **Pijlspeer:** stelen met een duidelijk pijlvormig uiteinde.

Gebruik de verticale verlooprichting als je wilt dat de kleur over de hoogte van elke balk verandert. Gebruik de horizontale verlooprichting als het kleurverloop van de ene kant van de golfvorm naar de andere moet lopen. Effen kleur gebruikt één kleur en vermijdt de verwerking van verloopsegmenten. Kleurknooppunten bepalen de kleurstops van het verloop; de voorbeeldbalk toont hun volgorde.

## 11. Opdrachtregelinterface <!-- anchor: command-line -->

Audio-SWARM bevat een opdrachtregelinterface die dezelfde verwerkingskern gebruikt als de desktoptoepassing. De grafische interface wordt niet geopend.

Voer opdrachten uit vanuit de projectmap van Audio-SWARM:

`python3 -m app.cli --help`

Beschikbare opdrachten:

-   `waveform` rendert conventionele golfvormafbeeldingen van een audiobestand of map.
-   `circular` rendert circulaire golfvormen, radiale spectra of minimalistische circulaire visualisaties.
-   `sinusoidal` rendert een lineaire of circulaire sinusgolf.
-   `artwork` sluit albumhoezen in audiotracks in een map in.
-   `languages` toont de taalcodes die beschikbaar zijn voor de CLI.

Voorbeelden:
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```

Gebruik `--lang` om de taal voor CLI-berichten te selecteren en `--quiet` om gewone voortgangsberichten te onderdrukken. Als je alle opties voor een opdracht wilt zien, voeg je `--help` toe, bijvoorbeeld:

`python3 -m app.cli sinusoidal --help`

## 12. Problemen oplossen <!-- anchor: troubleshooting -->

-   **Geen bestanden gevonden:** controleer of het pad juist is en een ondersteund bestandstype bevat voor de geselecteerde werkruimte.
-   **Ontbrekende afbeeldingen of onvolledige koppelingen:** Albumhoezen koppelen en Videoposter koppelen afzonderlijk gesorteerde lijsten op basis van hun positie. Controleer de bestandsnamen en het aantal bestanden in elke lijst.
-   **Onverwachte uitvoerlocatie:** controleer de voltooiingsmelding en de naam van de uitvoermap van de werkruimte.
-   **Een bestand is vervangen:** uitvoernamen kunnen overeenkomen met bestanden uit eerdere runs. Maak back-ups of verplaats resultaten voordat je een batch opnieuw uitvoert.
-   **Insluiten mislukt:** controleer het toepassingslogboek en verifieer dat FFmpeg is geïnstalleerd en het bronbestand kan lezen. Voor sommige audioformaten is ook Mutagen vereist.
-   **Renderen duurt lang of gebruikt veel geheugen:** verlaag de pixelafmetingen, verklein de batch of gebruik minder balken en verloopsegmenten.
-   **De Help voor een taal ontbreekt:** Audio-SWARM gebruikt `help/en.md` als het Help-bestand voor de geselecteerde taal niet beschikbaar is.

Als een probleem blijft bestaan, bewaar dan de logtekst en vermeld bij het melden de geselecteerde werkruimte, modus, bestandsindeling en instellingen.

## 13. Talen en bijdragen <!-- anchor: languages-contributions -->

Interfacevertalingen worden opgeslagen als JSON-bestanden in `languages/`. Help-documenten zijn Markdown-bestanden in `help/` en Info-documenten zijn Markdown-bestanden in `about/`. Zowel JSON- als Markdown-bestanden gebruiken de taalcode als bestandsnaam, bijvoorbeeld `en.md` = Engels, `fr.md` = Frans of `ja.md` = Japans.

Je kunt rechtstreeks vanuit de Audio-SWARM-interface bijdragen aan een vertaling via **📘 Help / Info / Vertaling** en vervolgens het tabblad Vertaling.

## 14. De vertaaltool van Audio-SWARM <!-- anchor: translation-tool -->

#### [Je vertaling indienen op GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

Met de vertaaltool kun je Audio-SWARM rechtstreeks vanuit de toepassing naar een andere taal vertalen of een bestaande vertaling corrigeren. Je kunt ook meteen controleren of een vertaalde functie niet te lang is. Je hoeft JSON-bestanden dus niet handmatig te bewerken.

![De vertaaltool in Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Een vertaling maken <!-- anchor: creating-a-translation -->

Klik op **Nieuwe vertaling** om een vertaalproject te maken.

Er verschijnt een dialoogvenster met twee taalselecties:

![Een nieuwe vertaling maken](images/new-translation.jpg "align=center caption=alt")

-   **Vertalen vanuit:** de oorspronkelijke taal waaruit je wilt vertalen. Engels wordt aanbevolen, maar je kunt ook een andere taal selecteren. Deze lijst bevat alleen talen waarvoor al een vertaling in Audio-SWARM bestaat.
-   **Vertalen naar:** de taal waarin je wilt vertalen. De lijst bevat 172 talen uit het taalwoordenboek. Voor de Audio-SWARM-taallijst is ISO 639-1 gebruikt, met taalcodes van twee letters. Eén uitzondering: `tw` is geen officiële ISO 639-1-taalcode. Deze code wordt als aangepaste code voor Traditioneel Chinees gebruikt, in plaats van zh-TW of zh-Hant. Om het eenvoudig te houden, is het systeem met tweelettercodes behouden en zijn drielettercodes zoals `pcm` uitgesteld.

Nadat je beide talen hebt geselecteerd, klik je op **OK** om de vertaling te maken.

Audio-SWARM maakt een nieuw taalbestand op basis van een kopie van de geselecteerde brontaal. Het nieuwe bestand bevat dus aanvankelijk de oorspronkelijke tekst, inclusief speciale tekens, emoji's, regeleinden en variabelen zoals `{filename}` of `{value}`. Er wordt niets automatisch verwijderd of vervangen.

De nieuwe taal wordt vervolgens toegevoegd aan je vertaalprojecten.

### Vertaalinterface <!-- anchor: translation-interface -->

De editor toont twee kolommen:

-   **Linkerkolom --- Bron:** toont de oorspronkelijke tekst uit de taal die is geselecteerd bij **Vertalen vanuit**. Deze kolom is je referentie en kan niet worden gewijzigd. Je kunt woorden of zinnen selecteren en %% Ctrl %% + %% C %% gebruiken om tekst te kopiëren als je per ongeluk iets hebt gewist in de andere kolom dat niet verwijderd had mogen worden. Dat is de enige handeling die je in deze kolom kunt uitvoeren.

-   **Rechterkolom --- Vertaling:** bevat de tekst uit je doeltaalbestand. Hier schrijf of corrigeer je de vertalingen.

Elke invoer komt overeen met dezelfde invoer in de brontaal. Secties zijn gescheiden om de tekst gemakkelijker te kunnen doorlopen.

Klik op een vertaalinvoer om deze te bewerken. Je kunt tekst tussen de twee kolommen selecteren, kopiëren en plakken wanneer dat nodig is.

### Belangrijk! <!-- anchor: important -->

-   **Behoud speciale elementen zoals `{variables}`, `\\n`, leestekens en andere opmaakmarkeringen** wanneer deze in de oorspronkelijke tekst voorkomen. Audio-SWARM kan deze elementen gebruiken; verwijder ze dus niet per ongeluk.

#### Je kunt invoeren onvertaald laten en er later op terugkomen door op de knop Opslaan te klikken.

### Vertaalprojecten <!-- anchor: translation-projects -->

De projectlijst bevat de talen die je hebt aangemaakt of waaraan je momenteel werkt.

![Vertaalprojecten](images/translation-project.jpg "align=center caption=alt")

Als je aan meerdere vertalingen werkt, selecteer je de taal die je wilt bewerken in de projectlijst. Je kunt tussen projecten wisselen zonder telkens een nieuwe vertaling te maken.

Je vertalingen worden opgeslagen in hun eigen taalbestanden, zodat elk project afzonderlijk blijft.

### De drie knoppen onderaan <!-- anchor: the-three-buttons-at-the-bottom -->

**Nieuwe vertaling**

Maakt een nieuw vertaalproject. Kies de brontaal bij **Vertalen vanuit:** en de doeltaal bij **Vertalen naar:**. Het bestand voor de doeltaal wordt gemaakt op basis van het bronbestand en als vertaalproject geregistreerd.

**Vertaling opslaan**

Slaat je huidige vertaling op in het bijbehorende taalbestand. Je kunt je werk op elk moment opslaan, ook als de vertaling nog niet compleet is.

Het wordt aanbevolen om tijdens het vertalen regelmatig op te slaan.

**GUI herladen**

Laadt de Audio-SWARM-interface opnieuw met de taal van het **momenteel geselecteerde** vertaalproject.

Deze knop is vooral handig tijdens het vertalen, omdat je je werk in de echte toepassing kunt bekijken in plaats van alleen op de tekst in de editor te vertrouwen.

Je kunt bijvoorbeeld:

1. Verschillende invoeren vertalen.
2. Op **Vertaling opslaan** klikken.
3. Op **GUI herladen** klikken.
4. Audio-SWARM schakelt de interface over naar de taal die je aan het vertalen bent.
5. Controleer menu's, knoppen, tabbladen, labels en andere interface-elementen om te zien hoe je vertalingen er in hun echte context uitzien.

Dit is een livevoorbeeld van je vertaling in Audio-SWARM. Zo kun je ontdekken of formuleringen te lang, onduidelijk, onjuist of ongeschikt voor de interface zijn.

**Belangrijk:** GUI herladen wijzigt de taal die Audio-SWARM op dat moment weergeeft. Als je vertaling onvolledig is, kunnen onvertaalde invoeren nog in de oorspronkelijke taal verschijnen. Dat is normaal en maakt het mogelijk om de toepassing tijdens het vertalen te blijven gebruiken. **Verwijder geen invoeren voordat je op Opslaan hebt geklikt!** Als je dat wel doet, zullen delen van de GUI geen tekst meer bevatten wanneer je de GUI herlaadt in de taal die je aan het vertalen bent.

Je kunt terugkeren naar een andere taal via de taalselectie/herlaadfunctie bij het thema.

### Tips voor vertalers <!-- anchor: tips-for-translators -->

-   Je hoeft niet alles in één sessie te vertalen.
-   Sla je werk regelmatig op.
-   Gebruik GUI herladen om je vertalingen in hun context te controleren.
-   Kies duidelijke, natuurlijke en beknopte formuleringen die geschikt zijn voor software-interfaces.
-   Vermijd onnodig lange vertalingen voor knoppen, tabbladen en labels.
-   Wijzig variabelen, opmaakmarkeringen of speciale tekens niet tenzij je zeker weet dat ze aangepast moeten worden.
-   Als een vertaling er vreemd uitziet in de toepassing, ga dan terug naar de editor, corrigeer de tekst, sla op en laad de GUI opnieuw.

## [Je vertaling indienen](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

Als je wilt bijdragen aan Audio-SWARM, kun je je vertaalde taalbestand insturen.

1. **Zoek je vertaalbestand.** Open de installatiemap van Audio-SWARM en zoek de map **`languages`** (zichtbaar naast `main.py` en de Audio-SWARM-launcher). Open deze map en zoek het bestand met de **tweelettercode van de taal die je hebt vertaald** (bijvoorbeeld `fr` voor Frans, `de` voor Duits of `ja` voor Japans). Bestandsextensies zoals `.json` zijn mogelijk niet zichtbaar, afhankelijk van de instellingen van je besturingssysteem.
2. Ga naar de [**GitHub Discussions-pagina van Audio-SWARM**](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3. Open de discussie voor het indienen van vertalingen en voeg je bestand toe aan je reactie.

Je hoeft de broncode niet aan te passen en geen pull request in te dienen.

Je mag een pseudoniem GitHub-account gebruiken als je je echte identiteit liever niet bekendmaakt.

Alle bijdragen zijn welkom. Bedankt dat je Audio-SWARM voor meer mensen toegankelijk helpt maken!

Bedankt dat je Audio-SWARM voor meer mensen toegankelijk helpt maken.

## Het Help-bestand vertalen <!-- anchor: translate-the-help-file -->

**Kopieer het Engelse bestand uit de map `help`**, vertaal de lopende tekst en koppen en sla het op met de juiste taalcode. Laat Help-HTML-ankers en de doelen in de inhoudsopgave ongewijzigd, zodat sectielinks blijven werken. Sla het bestand op als UTF-8!

Vertaal geen bestandsnamen, codevoorbeelden, instellings-ID's of mapnamen wanneer deze moeten overeenkomen met de toepassing. Houd vertalingen in lijn met het Engelse masterbestand en meld onduidelijke formuleringen of verouderd gedrag. Als een Help- of Info-bestand voor een bepaalde taal ontbreekt, gebruikt Audio-SWARM het overeenkomstige Engelse document.

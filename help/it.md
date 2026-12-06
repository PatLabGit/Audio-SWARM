# Guida di Audio-SWARM

- [Indice](#contents)

**Audio-SWARM**: generatore di forme d’onda audio e strumento batch per artwork e copertine di album.

Audio-SWARM crea artwork basati sulle forme d’onda e altre visualizzazioni audio, elabora immagini in batch e può associare copertine ai file audio e video supportati.

- **Generatore di forme d’onda** crea forme d’onda lineari a barre o sinusoidali.
- **Forma d’onda circolare** crea forme d’onda circolari a barre, spettri radiali, linee circolari minimaliste e onde sinusoidali circolari.
- **Associazione copertine** abbina immagini esistenti ai file audio e incorpora le copertine quando il formato lo consente.
- **Poster video** abbina immagini ai file video e aggiunge artwork poster ai contenitori video supportati.

L’area di lavoro **Formato di output** controlla i formati immagine, la trasparenza, gli sfondi a tinta unita e le immagini di sfondo. Audio-SWARM può esportare immagini raster e grafiche vettoriali scalabili. L’opzione **Genera solo immagini** evita l’incorporamento delle copertine nei file audio e crea soltanto i file immagine.

Le immagini generate possono essere usate come copertine di album, artwork con forme d’onda incorniciati, decorazioni murali e stampe di grande formato. Le dimensioni massime dipendono dall’area di lavoro e dalla modalità: il generatore di forme d’onda e gli strumenti di ridimensionamento consentono dimensioni fino a 12.000 pixel; le immagini circolari supportano fino a 12.000 × 12.000 pixel.

## Indice <!-- anchor: contents -->

- [1. Che cos’è Audio-SWARM?](#what-is-swarm)
  ├── [Output delle immagini](#image-output)
  └── [Incorporare le copertine e preservare l’audio](#embedding-artwork-and-preserving-audio)
- [2. Avvio rapido](#quick-start)
  ├── [Informazioni sui cursori](#about-sliders)
  └── [Avviso su Vertical Flow](#warning-about-vertical-flow)
- [3. Comprendere l’interfaccia](#interface)
  └── [Area di lavoro Formato di output](#output-format-workspace)
- [4. Generatore di forme d’onda](#sound-wave-maker)
  ├── [Tela e risoluzione](#canvas-resolution)
  ├── [Stile della forma d’onda](#waveform-style)
  ├── [Sinusoidale](#sinusoidal)
  ├── [Colori](#colors)
  └── [Formato di output](#output-format)
- [5. Forma d’onda circolare](#circular-waveform)
  ├── [Impostazioni condivise](#shared-settings)
  ├── [Modalità: forma d’onda circolare](#mode-circular-waveform)
  ├── [Modalità: spettro radiale](#mode-radial-spectrum)
  ├── [Modalità: forma d’onda circolare minimale](#mode-minimal-circular-waveform)
  ├── [Modalità: onda sinusoidale](#mode-sinusoidal-wave)
  └── [Colori e impostazioni di output condivisi](#shared-colors-and-output-settings)
- [6. Associazione copertine](#bulk-artwork-linker)
  ├── [Ridimensionamento immagini](#image-resizing)
  └── [Output audio](#audio-output)
- [7. Poster video](#video-poster)
  ├── [Ridimensionamento immagini](#image-resizing-1)
  └── [Output video](#video-output)
- [8. Elaborazione batch e cartelle di output](#batch-output)
- [9. Risoluzione e prestazioni](#resolution-performance)
- [10. Riferimento a colori e geometrie](#colors-geometry)
- [11. Interfaccia a riga di comando](#command-line)
- [12. Risoluzione dei problemi](#troubleshooting)
- [13. Lingue e contributi](#languages-contributions)
- [14. Strumento di traduzione di Audio-SWARM](#translation-tool)
  ├── [Creare una traduzione](#creating-a-translation)
  ├── [Interfaccia di traduzione](#translation-interface)
  ├── [Importante!](#important)
  ├── [Progetti di traduzione](#translation-projects)
  ├── [I tre pulsanti in basso](#the-three-buttons-at-the-bottom)
  └── [Consigli per i traduttori](#tips-for-translators)
- [15. Inviare la traduzione](#submit-translation)
- [Tradurre il file della guida](#translate-the-help-file)

## 1. Che cos’è Audio-SWARM? <!-- anchor: what-is-swarm -->

**Audio-SWARM** crea artwork visivi a partire da file audio e può aggiungere copertine ai formati audio e video supportati. Le sue aree di lavoro principali sono:

- **Generatore di forme d’onda** crea barre tradizionali o onde sinusoidali lineari. Offre flusso verticale o orizzontale dei colori, geometria delle barre, colori, sfumature e impostazioni di risoluzione.
- **Forma d’onda circolare** crea barre circolari, visualizzazioni dello spettro radiale, linee circolari minimaliste e onde sinusoidali disposte ad anello.
- **Formato di output** controlla il formato immagine, la trasparenza, gli sfondi a tinta unita e le immagini di sfondo per l’artwork delle forme d’onda.
- **Associazione copertine** abbina le immagini esistenti ai file audio nella cartella selezionata e incorpora la copertina quando il formato audio lo supporta. I file vengono abbinati in base all’ordine alfabetico dei nomi.
- **Poster video** abbina le immagini ai file video e aggiunge l’immagine come artwork poster quando il contenitore video lo supporta.
- **Aiuto / Informazioni / Traduzione** contiene la documentazione, le informazioni sull’applicazione e lo strumento di traduzione (sì, ho inserito anche uno strumento di traduzione 😁).

### Output delle immagini <!-- anchor: image-output -->

Il generatore di forme d’onda e la forma d’onda circolare supportano **PNG, JPG, WEBP, SVG e PDF**. SVG e PDF sono formati vettoriali e restano scalabili. PNG supporta la trasparenza. JPG non la supporta: quando viene selezionato, l’opzione di trasparenza viene disattivata automaticamente. WEBP, SVG e PDF non vengono incorporati direttamente come copertine audio. Se è richiesto l’incorporamento con uno di questi formati, Audio-SWARM usa una copia PNG per la copertina incorporata e conserva il formato selezionato per l’immagine autonoma.

### Incorporare le copertine e preservare l’audio <!-- anchor: embedding-artwork-and-preserving-audio -->

Quando il formato lo consente, Audio-SWARM incorpora le copertine in una nuova copia di output dei file audio **MP3, OGG/OGA, FLAC, M4A e AIFF/AIF**. Per incorporare le copertine in OGG/OGA e AIFF/AIF è necessario il pacchetto Python opzionale `mutagen`. In questo flusso di lavoro WAV non incorpora le copertine: il file audio e l’immagine vengono salvati uno accanto all’altra.

**AAC raw viene gestito separatamente:** Audio-SWARM inserisce il flusso audio AAC originale in un contenitore M4A e crea un file con nome terminante in `_with_art.m4a`. Il flusso audio non viene ricodificato né ricampionato.

Audio-SWARM non modifica il file audio sorgente. Quando crea un file di output con la copertina incorporata, copia il flusso audio codificato originale senza ricodificarlo né ricampionarlo. Per calcolare la forma d’onda può essere usata una copia temporanea per l’analisi; questa viene eliminata al termine e non viene usata come audio di output salvato.

## 2. Avvio rapido <!-- anchor: quick-start -->

1. **Scegli l’ingresso.** In **Generatore di forme d’onda** o **Forma d’onda circolare**, seleziona un file audio supportato oppure una cartella per l’elaborazione batch. Usa **Sfoglia** oppure trascina un file o una cartella supportati sulla finestra di Audio-SWARM.
   - **Associazione copertine** richiede una cartella contenente file audio e immagini delle copertine.
   - **Poster video** richiede una cartella contenente file video e immagini poster associate.
2. **Seleziona l’area di lavoro** adatta all’attività: Generatore di forme d’onda, Forma d’onda circolare, Formato di output, Associazione copertine o Poster video.
3. Regola le impostazioni. Se non sai da dove iniziare, usa i valori predefiniti. Generatore di forme d’onda e Forma d’onda circolare usano PNG per impostazione predefinita. Usa **Formato di output** per scegliere un altro formato o configurare uno sfondo.
4. Premi il pulsante di generazione o elaborazione. Controlla lo stato, la barra di avanzamento e il registro in basso. Trascinare un file o una cartella seleziona soltanto l’ingresso: non avvia l’elaborazione.
5. Al termine, controlla la cartella di output indicata nel registro o nel messaggio di completamento.

Generatore di forme d’onda e Forma d’onda circolare elaborano le cartelle in modo ricorsivo e mantengono nella destinazione la struttura delle sottocartelle sorgenti. Associazione copertine e Poster video abbinano i file nella cartella selezionata usando elenchi di nomi ordinati separatamente. Non cercano di indovinare quale immagine appartenga a quale file: assicurati che l’ordine alfabetico produca gli abbinamenti desiderati.

### Informazioni sui cursori <!-- anchor: about-sliders -->

![I cursori possono essere molto precisi se fai clic accanto alla maniglia](images/beside-cursor.png "align=center caption=alt")

Scegli il valore desiderato, quindi regolalo con precisione facendo clic accanto alla maniglia del cursore.

### Avviso su Vertical Flow <!-- anchor: warning-about-vertical-flow -->

![Avviso Vertical Flow](images/warning-vertical-flow.png "align=center caption=alt")

In **Generatore di forme d’onda → Stile della forma d’onda → Verticale (il colore cambia con l’altezza)**, l’elaborazione può richiedere molto più tempo rispetto alle altre opzioni, soprattutto con una sfumatura multicolore. Il registro potrebbe aggiornarsi lentamente durante il rendering. Le immagini grandi e i batch numerosi richiedono più tempo: attendi il completamento prima di chiudere l’applicazione. Nel frattempo, un caffè non si prepara da solo.

## 3. Comprendere l’interfaccia <!-- anchor: interface -->

Audio-SWARM è organizzato in aree di lavoro nel pannello sinistro:

- **Generatore di forme d’onda:** barre lineari o onda sinusoidale lineare.
- **Forma d’onda circolare:** forma d’onda circolare, spettro radiale, forma d’onda circolare minimale o onda sinusoidale circolare.
- **Formato di output:** formato immagine, trasparenza, colore di sfondo uniforme e opzioni per l’immagine di sfondo.
- **Associazione copertine:** abbina file immagine e file audio in una cartella.
- **Poster video:** abbina file immagine e file video in una cartella.
- **Aiuto / Informazioni / Traduzione:** documentazione, informazioni sull’applicazione e strumenti di traduzione.

La casella **Genera solo immagini** nella barra laterale indica al Generatore di forme d’onda e alla Forma d’onda circolare di creare file immagine senza incorporare copertine nei file audio.

### Area di lavoro Formato di output <!-- anchor: output-format-workspace -->

- **Formato immagine di output:** scegli PNG, JPG, WEBP, SVG o PDF. SVG e PDF restano formati vettoriali scalabili.
- **Trasparenza:** disponibile per i formati che la supportano. JPG disattiva automaticamente la trasparenza.
- **Scegli colore di sfondo:** seleziona un colore uniforme per lo sfondo. Il controllo del colore è bloccato quando la trasparenza è attiva.
- **Scegli immagine di sfondo:** seleziona un’immagine da usare dietro la forma d’onda. È disponibile con tutti i formati di output. Durante l’elaborazione, la copia di lavoro dell’immagine viene ridimensionata in modo che il lato più lungo non superi 6.000 pixel; ciò non riduce le dimensioni finali dell’artwork.
- **Riempi (ritaglia):** riempie la tela con l’immagine di sfondo, ritagliandola se necessario.
- **Piastrelle (motivo):** ripete l’immagine di sfondo su tutta la tela. Imposta il numero di colonne, la spaziatura e l’opacità. **Adatta le righe esattamente (leggera deformazione, nessun margine)** regola il motivo per riempire le righe disponibili senza margini; se è disattivato, le proporzioni dell’immagine vengono mantenute e possono restare dei margini.
- **Mantieni le immagini accanto agli audio con copertina incorporata:** attiva per impostazione predefinita. Se attiva, l’immagine autonoma alla massima risoluzione viene conservata dopo l’incorporamento riuscito della copertina. Se disattivata, viene eliminata dopo l’incorporamento riuscito. Se l’incorporamento non riesce, l’immagine autonoma viene conservata.

Altri elementi dell’interfaccia:

- **Campo del percorso di input e Sfoglia:** selezionano un file o una cartella per l’area di lavoro attiva.
- **Trascina e rilascia:** trascina un file audio supportato o una cartella sull’applicazione per selezionarlo. In **Formato di output**, trascinando un’immagine la si seleziona come immagine di sfondo; non è possibile rilasciare altri tipi di file.
- **Selettore della lingua:** cambia la lingua dell’interfaccia e carica la guida corrispondente, se disponibile. Se manca una guida tradotta, Audio-SWARM usa quella inglese.
- **Barra di avanzamento e riga di stato:** mostrano l’operazione corrente e il relativo avanzamento.
- **Registro:** registra file trovati, output creati, avvisi ed errori.
- **Annulla:** richiede l’interruzione del batch attivo. Un file già in fase di rendering o codifica potrebbe dover completare il passaggio corrente prima che l’annullamento abbia effetto.

Alcune impostazioni sono condivise. In particolare, colori, direzione della sfumatura, formato di output, trasparenza e sfondo si applicano sia al Generatore di forme d’onda sia alla Forma d’onda circolare. La geometria selezionata nel Generatore di forme d’onda influisce anche sulle modalità circolari a barre. Modifica le impostazioni condivise, torna all’area di lavoro desiderata e avvia la generazione da lì.

Alcune pagine sono più alte della finestra. Usa la barra di scorrimento verticale o la rotellina del mouse per raggiungere i controlli più in basso.

## 4. Generatore di forme d’onda <!-- anchor: sound-wave-maker -->

![Esempio di forma d’onda con sfumatura verticale](images/sound-wave-maker.png "align=center caption=alt")

Il Generatore di forme d’onda crea un’immagine per ogni file audio supportato. Le sottoschede raggruppano i controlli in base alla loro funzione.

Quando elabori una cartella, i risultati vengono salvati in `Waveform_Outputs`, mantenendo al suo interno la struttura delle sottocartelle sorgenti. Con **Genera solo immagini** attivo, le immagini vengono salvate in `Images_only`. Per un singolo file, l’output viene collocato accanto al file sorgente.

### Tela e risoluzione <!-- anchor: canvas-resolution -->

- **Preimpostazioni canvas:** scegli una dimensione della tela e un rapporto d’aspetto predefiniti. Selezionando una preimpostazione vengono impostate larghezza e altezza.
- **Larghezza area / Altezza area:** imposta le dimensioni dell’immagine da 10 a 12.000 pixel.
- **Numero di barre:** controlla il numero di barre, da 20 a 650. Meno barre producono una forma d’onda più semplice e meno densa; più barre producono una forma d’onda più fitta e possono aumentare il tempo di elaborazione.
- **Risoluzione dei segmenti del gradiente:** controlla il numero di segmenti di colore usati per renderizzare le sfumature, da 5 a 200. Più segmenti possono rendere le transizioni più morbide, ma possono aumentare il tempo di elaborazione, soprattutto con Vertical Flow.
- **Risoluzione di stampa (DPI):** imposta i metadati della risoluzione di stampa. Non modifica le dimensioni in pixel. A parità di dimensioni in pixel, un DPI più alto corrisponde a una stampa fisica più piccola.

### Stile della forma d’onda <!-- anchor: waveform-style -->

**Direzione della sfumatura**

- **Verticale (il colore cambia con l’altezza)** applica i colori della sfumatura lungo l’altezza di ogni barra.
- **Orizzontale (il colore cambia da sinistra a destra)** applica i colori lungo la forma d’onda, da sinistra a destra.

**Geometria della forma d’onda**

- **Barre classiche (sommità piatta):** barre rettangolari con estremità piatte.
- **Capsule arrotondate:** barre con estremità arrotondate.
- **Indicatori circolari:** steli sottili con un cappuccio circolare su ogni picco.
- **Picchi appuntiti:** barre che si assottigliano fino a terminare con punte.
- **Freccia-lancia (stelo sottile con punta):** barre con estremità a forma di freccia.

Ogni barra rappresenta l’ampiezza del segnale audio in un breve intervallo. La sua altezza riflette il livello del segnale; l’impostazione geometrica modifica il modo in cui viene disegnato il picco.

### Sinusoidale <!-- anchor: sinusoidal -->

Selezionando la sottoscheda **Sinusoidale**, le barre tradizionali vengono sostituite da un’onda oscillante continua. Le stesse impostazioni sono disponibili nelle modalità sinusoidali lineare e circolare; per la modalità circolare si aggiungono i controlli del raggio dell’anello.

- **Cicli di oscillazione:** imposta il numero di cicli completi lungo la linea. L’intervallo disponibile va da 1 a 1.000.
- **Ampiezza:** controlla l’ampiezza delle oscillazioni nell’area di disegno disponibile.
- **Compressione:** modifica la distribuzione dei cicli lungo la linea. I valori positivi concentrano i cicli verso il centro; quelli negativi li concentrano verso le estremità; zero mantiene una distribuzione uniforme.
- **Forma d’onda:** seleziona **Seno**, **Triangolare**, **Dente di sega** o **Quadra**.
- **Arrotondamento dei picchi:** modifica il carattere dei picchi. Per un’onda sinusoidale, i valori più bassi rendono la forma più appuntita e quelli più alti più arrotondata. Per le altre forme d’onda, regola il carattere armonico.
- **Inviluppo:** controlla come varia l’ampiezza dell’onda lungo la sua lunghezza:
  - **Segui l’audio:** segue il profilo di ampiezza dell’audio.
  - **Morbido:** rende più graduali le variazioni di ampiezza determinate dall’audio.
  - **Netto:** aumenta il contrasto tra le parti più silenziose e quelle più forti.
  - **Campana:** applica un profilo basato sull’audio e ponderato verso il centro.
  - **Estremità:** applica un profilo basato sull’audio e ponderato verso le estremità.
  - **Dissolvenza in entrata:** applica un profilo basato sull’audio che aumenta dall’inizio.
  - **Dissolvenza in uscita:** applica un profilo basato sull’audio che diminuisce verso la fine.
  - **Piatto:** produce un’ampiezza costante e non usa il segnale audio. Crea un’onda uniforme, utile per verificare le altre impostazioni sinusoidali.
- **Spessore della linea:** controlla lo spessore della linea renderizzata.

La modalità sinusoidale lineare usa le dimensioni della tela, i colori, le impostazioni del gradiente e le opzioni di Formato di output del Generatore di forme d’onda. Quando la sottoscheda Sinusoidale è attiva, viene renderizzata l’onda sinusoidale al posto delle barre tradizionali.

### Colori <!-- anchor: colors -->

La sottoscheda Colori consente di creare una sfumatura o di usare un solo colore uniforme.

- **Nodi colore:** ogni pulsante Colore rappresenta un punto colore della sfumatura. Fai clic per aprire il selettore del colore. La barra di anteprima mostra la fusione dei colori selezionati.
- **Aggiungi nodo colore:** aggiunge un altro punto della sfumatura. Sono supportati fino a 24 nodi.
- **Rimuovi ultimo nodo:** rimuove un punto colore. In modalità sfumatura rimangono almeno due nodi.
- **Inverti direzione del gradiente:** inverte l’ordine dei colori della sfumatura.
- **Colore uniforme (veloce, senza segmenti):** usa un unico colore selezionato per tutta la forma d’onda, senza suddivisione in segmenti di gradiente. È più veloce, soprattutto con Vertical Flow. In questa modalità l’inversione del gradiente e l’elaborazione dei segmenti sono disattivate.

### Formato di output <!-- anchor: output-format -->

Usa l’area di lavoro separata **Formato di output** per scegliere PNG, JPG, WEBP, SVG o PDF, configurare la trasparenza e selezionare uno sfondo a tinta unita o un’immagine. Consulta la descrizione dell’area di lavoro Formato di output nella sezione sull’interfaccia e le impostazioni condivise descritte nella sezione Forma d’onda circolare.

## 5. Forma d’onda circolare <!-- anchor: circular-waveform -->

![Forma d’onda circolare verso l’esterno — geometria Capsule arrotondate](images/circular-waveform.png "align=center caption=alt")

La Forma d’onda circolare crea visualizzazioni circolari a partire da file audio. Seleziona una delle modalità disponibili.

### Impostazioni condivise <!-- anchor: shared-settings -->

- **Dimensione di uscita (pixel quadrati):** imposta le dimensioni dell’immagine quadrata, da 256 a 12.000 pixel per lato.
- **Rotazione (gradi):** ruota l’artwork generato da 0° a 359°.

### Modalità: forma d’onda circolare <!-- anchor: mode-circular-waveform -->

Visualizza le barre della forma d’onda disposte attorno a un cerchio.

- **Raggio interno:** controlla le dimensioni dello spazio vuoto al centro.
- **Verso l’esterno / Verso l’interno:** determina se le barre si estendono allontanandosi dalla linea di base circolare, verso il centro o in entrambe le direzioni. Deve rimanere selezionata almeno una direzione.
- **Geometria della forma d’onda:** usa la geometria selezionata in Generatore di forme d’onda → Stile della forma d’onda.

### Modalità: spettro radiale <!-- anchor: mode-radial-spectrum -->

Visualizza l’energia delle frequenze audio come barre radiali disposte attorno a un cerchio.

- **Raggio interno:** controlla le dimensioni dell’apertura centrale.
- **Bande di frequenza:** imposta il numero di bande di frequenza rappresentate attorno al cerchio.
- **Sensibilità:** controlla l’intensità visiva delle barre dello spettro.
- **Verso l’esterno / Verso l’interno:** determina la direzione in cui si estendono le barre.

### Modalità: forma d’onda circolare minimale <!-- anchor: mode-minimal-circular-waveform -->

Disegna una linea continua attorno a un cerchio invece di barre individuali.

- **Raggio di base:** controlla il raggio di base della linea circolare.
- **Ampiezza dell’onda:** controlla quanto la linea si allontana dal raggio di base.
- **Spessore della linea:** controlla lo spessore della linea.

Questa modalità non usa il selettore della geometria della forma d’onda né i controlli di direzione Verso l’interno/Verso l’esterno.

### Modalità: onda sinusoidale <!-- anchor: mode-sinusoidal-wave -->

Disegna un’onda sinusoidale continua attorno a un anello. Usa gli stessi controlli **Cicli di oscillazione**, **Ampiezza**, **Compressione**, **Forma d’onda**, **Arrotondamento dei picchi**, **Inviluppo** e **Spessore della linea** descritti nella sezione Generatore di forme d’onda → Sinusoidale.

- **Raggio interno:** imposta il limite interno dell’anello.
- **Raggio esterno:** imposta il limite esterno dell’anello.

L’onda sinusoidale usa la dimensione della tela circolare, la rotazione, i colori, le impostazioni del gradiente e le opzioni di Formato di output.

### Colori e impostazioni di output condivisi <!-- anchor: shared-colors-and-output-settings -->

La Forma d’onda circolare condivide con il Generatore di forme d’onda i nodi colore, la direzione del gradiente, il formato di output, la trasparenza, le impostazioni dello sfondo, il DPI e la preferenza per l’incorporamento delle copertine. Le impostazioni Vertical Flow e Horizontal Flow in Generatore di forme d’onda → Stile della forma d’onda influiscono anche sul modo in cui i colori vengono applicati all’artwork circolare.

Quando elabori una cartella, i risultati vengono salvati in `Circular_Waveform_Outputs`, mantenendo la struttura delle sottocartelle sorgenti. Con **Genera solo immagini** attivo, le immagini vengono salvate in `Images_only`. Le diverse modalità circolari usano suffissi distinti nei nomi dei file.

## 6. Associazione copertine <!-- anchor: bulk-artwork-linker -->

Associazione copertine abbina i file audio supportati (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) alle immagini **PNG, JPG o JPEG** presenti nella cartella selezionata.

Ordina separatamente gli elenchi dei nomi dei file audio e delle immagini, quindi abbina i file in base alla posizione negli elenchi. Prima di iniziare, rinomina i file in modo che l’ordine alfabetico corrisponda agli abbinamenti desiderati. Lo strumento esamina soltanto il livello superiore della cartella selezionata, non le sottocartelle. Se il numero di file audio e immagini è diverso, elabora soltanto le coppie complete disponibili e registra un avviso.

### Ridimensionamento immagini <!-- anchor: image-resizing -->

Il ridimensionatore opzionale può usare una preimpostazione oppure larghezza e altezza personalizzate da 10 a 12.000 pixel. Con il mantenimento delle proporzioni attivo, l’immagine viene adattata alla tela di destinazione e possono essere aggiunti margini. Se il mantenimento delle proporzioni è disattivato, l’immagine viene deformata fino a raggiungere esattamente le dimensioni richieste. Il ridimensionamento richiede Pillow; se Pillow non è disponibile, viene usata l’immagine originale.

### Output audio <!-- anchor: audio-output -->

Quando l’incorporamento è supportato, i risultati MP3, OGG/OGA, FLAC, M4A e AIFF/AIF vengono salvati come nuovi file con `_with_art` nel nome. Gli ingressi AAC raw vengono inseriti in un contenitore M4A mantenendo invariato il flusso audio AAC. In questo flusso di lavoro WAV non memorizza copertine incorporate, quindi audio e immagine vengono salvati uno accanto all’altra. L’incorporamento delle copertine in OGG/OGA e AIFF/AIF richiede Mutagen.

**Audio-SWARM non ricodifica, rielabora, trasforma né modifica in altro modo il flusso audio originale.** L’output audio è una copia diretta dei dati audio originali, alla quale viene aggiunta separatamente la copertina quando l’incorporamento è supportato. Non si perde qualità audio tramite ricodifica, perché non viene eseguita alcuna ricodifica.

I risultati vengono salvati in `Merged_Tracks_Outputs`.

## 7. Poster video <!-- anchor: video-poster -->

Poster video abbina i file video alle immagini artwork associate e aggiunge l’immagine al video come poster.

I contenitori video supportati sono **MP4, M4V, MOV e MKV**. Le immagini associate supportate sono PNG, JPG e JPEG. Lo strumento abbina gli elenchi di nomi dei file video e delle immagini, ordinati separatamente, in base alla posizione. Se necessario, rinomina i file affinché l’ordine alfabetico corrisponda agli abbinamenti desiderati. Elabora soltanto il livello superiore della cartella selezionata e non cerca nelle sottocartelle. Se i due elenchi contengono numeri diversi di file, vengono elaborate soltanto le coppie complete disponibili e viene registrato un avviso.

### Ridimensionamento immagini <!-- anchor: image-resizing-1 -->

Il ridimensionatore opzionale usa le stesse preimpostazioni e gli stessi controlli per le dimensioni personalizzate disponibili in Associazione copertine. Larghezza e altezza possono essere impostate da 10 a 12.000 pixel. Con il mantenimento delle proporzioni attivo, l’immagine viene adattata alla tela di destinazione; altrimenti viene deformata fino a raggiungere esattamente le dimensioni richieste.

### Output video <!-- anchor: video-output -->

I risultati vengono salvati in `Video_Poster_Outputs`. I flussi video e audio vengono copiati senza ricodifica; l’immagine poster viene aggiunta al contenitore di output.

## 8. Elaborazione batch e cartelle di output <!-- anchor: batch-output -->

Generatore di forme d’onda e Forma d’onda circolare elaborano le cartelle in modo ricorsivo. Le cartelle di output mantengono la struttura delle sottocartelle sorgenti, evitando collisioni tra file con lo stesso nome collocati in cartelle diverse. Associazione copertine e Poster video elaborano soltanto il livello superiore della cartella selezionata.

- Generatore di forme d’onda: `Waveform_Outputs`
- Forma d’onda circolare: `Circular_Waveform_Outputs`
- Associazione copertine: `Merged_Tracks_Outputs`
- Poster video: `Video_Poster_Outputs`
- Genera solo immagini: `Images_only`

Per un singolo file audio nel Generatore di forme d’onda o nella Forma d’onda circolare, l’output viene collocato accanto al file sorgente. Prima di avviare un batch di grandi dimensioni, controlla la cartella selezionata e la posizione di output. Eseguendo di nuovo lo stesso lavoro, un output esistente con lo stesso nome può essere sostituito. Conserva copie di sicurezza dei file importanti ed evita di inserire file di input non correlati nelle cartelle di output generate.

## 9. Risoluzione e prestazioni <!-- anchor: resolution-performance -->

Larghezza e altezza della tela determinano le dimensioni dell’immagine in pixel. Il Generatore di forme d’onda e gli strumenti di ridimensionamento consentono dimensioni da 10 a 12.000 pixel. Le immagini circolari usano una tela quadrata da 256 a 12.000 pixel per lato. Il DPI controlla i metadati della risoluzione di stampa e non modifica le dimensioni in pixel.

Le immagini più grandi richiedono più memoria e tempo di elaborazione e producono file più grandi. Un numero maggiore di barre produce più barre e può renderle più strette. La risoluzione dei segmenti del gradiente controlla il numero di passaggi cromatici discreti usati dagli stili con gradiente segmentato: più segmenti possono rendere le transizioni più morbide, ma richiedono più tempo.

Il colore uniforme evita l’elaborazione dei segmenti del gradiente. Per una prima prova, usa dimensioni moderate e pochi file di input prima di avviare il rendering di un batch molto grande.

## 10. Riferimento a colori e geometrie <!-- anchor: colors-geometry -->

- **Barre classiche / Rettangolo:** barre tradizionali con estremità piatte.
- **Capsule arrotondate:** barre con estremità arrotondate.
- **Indicatori circolari:** stelo sottile con un cappuccio circolare sul picco.
- **Picchi appuntiti:** barre che si assottigliano fino a formare picchi triangolari.
- **Freccia-lancia:** steli con una testa distinta a forma di freccia.

Usa **Vertical Flow** quando vuoi che il colore cambi lungo l’altezza di ogni barra. Usa **Horizontal Flow** quando la sfumatura deve spostarsi da un lato all’altro della forma d’onda. Il colore uniforme usa un solo colore ed evita l’elaborazione dei segmenti del gradiente. I nodi colore definiscono i punti della sfumatura; l’anteprima ne mostra l’ordine.

## 11. Interfaccia a riga di comando <!-- anchor: command-line -->

Audio-SWARM include un’interfaccia a riga di comando che usa lo stesso motore di elaborazione dell’applicazione desktop. Non apre l’interfaccia grafica.

Esegui i comandi dalla cartella del progetto Audio-SWARM:

`python3 -m app.cli --help`

Comandi disponibili:

- `waveform` genera immagini di forme d’onda tradizionali da un file audio o da una cartella.
- `circular` genera forme d’onda circolari, spettri radiali o visualizzazioni circolari minimaliste.
- `sinusoidal` genera un’onda sinusoidale lineare o circolare.
- `artwork` incorpora copertine nei file audio di una cartella.
- `languages` elenca i codici lingua disponibili per la CLI.

Esempi:

```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```

Usa `--lang` per selezionare la lingua dei messaggi della CLI e `--quiet` per sopprimere i messaggi di avanzamento ordinari. Per visualizzare tutte le opzioni di un comando, aggiungi `--help`, ad esempio:

`python3 -m app.cli sinusoidal --help`

## 12. Risoluzione dei problemi <!-- anchor: troubleshooting -->

- **Nessun file trovato:** verifica che il percorso sia corretto e contenga un tipo di file supportato dall’area di lavoro selezionata.
- **Copertina mancante o abbinamento incompleto:** Associazione copertine e Poster video abbinano elenchi ordinati separatamente in base alla posizione. Controlla i nomi e il numero di file in ciascun elenco.
- **Posizione di output inattesa:** controlla il messaggio di completamento e il nome della cartella di output dell’area di lavoro.
- **Un file è stato sostituito:** i nomi di output possono coincidere con quelli delle esecuzioni precedenti. Esegui una copia di sicurezza o sposta i risultati prima di ripetere un batch.
- **Incorporamento non riuscito:** controlla il registro dell’applicazione e verifica che FFmpeg sia installato e riesca a leggere il file sorgente. Alcuni formati audio richiedono anche Mutagen.
- **Rendering lento o uso elevato della memoria:** riduci le dimensioni in pixel, il numero di file del batch oppure il numero di barre e segmenti del gradiente.
- **Guida mancante per una lingua:** Audio-SWARM usa `help/en.md` se il file della guida nella lingua selezionata non è disponibile.

Se il problema persiste, conserva il testo del registro e annota l’area di lavoro, la modalità, il formato del file e le impostazioni usate quando lo segnali.

## 13. Lingue e contributi <!-- anchor: languages-contributions -->

Le traduzioni dell’interfaccia sono archiviate come file JSON in `languages/`. I documenti della guida sono file Markdown nella cartella `help/`, mentre i documenti Informazioni si trovano in `about/`. Sia i file JSON sia quelli Markdown usano il codice della lingua come nome del file, ad esempio `en.md` = inglese, `fr.md` = francese o `ja.md` = giapponese.

Puoi contribuire a una traduzione direttamente dall’interfaccia di Audio-SWARM, in Aiuto / Informazioni / Traduzione → scheda Traduzione.

## 14. Strumento di traduzione di Audio-SWARM <!-- anchor: translation-tool -->

#### [Invia la tua traduzione su GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

Lo strumento di traduzione consente di tradurre Audio-SWARM in un’altra lingua o correggere una traduzione esistente direttamente dall’applicazione. Permette anche di verificare subito se il testo tradotto di una funzione è troppo lungo. Non è necessario modificare manualmente i file JSON.

![Lo strumento di traduzione all’interno di Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Creare una traduzione <!-- anchor: creating-a-translation -->

Fai clic su **Nuova traduzione** per creare un progetto di traduzione.

Apparirà una finestra con due selettori di lingua:

![Creare una nuova traduzione](images/new-translation.jpg "align=center caption=alt")

- **Traduci da:** la lingua originale da cui vuoi tradurre. È consigliato l’inglese, ma puoi selezionare un’altra lingua. L’elenco contiene soltanto le lingue per cui esiste già una traduzione in Audio-SWARM.
- **Traduci in:** la lingua in cui vuoi tradurre. L’elenco contiene 172 lingue disponibili nel dizionario. Per l’elenco delle lingue di Audio-SWARM ho usato ISO 639-1, con codici di due lettere. Un’eccezione: `tw` non è un codice ISO 639-1 ufficiale. È stato usato come codice personalizzato per il cinese tradizionale, invece di zh-TW o zh-Hant. Per semplicità, ho mantenuto il sistema a due lettere e rimandato codici a tre lettere come `pcm`.

Dopo aver selezionato entrambe le lingue, fai clic su **OK** per creare la traduzione.

Audio-SWARM crea un nuovo file lingua copiando quello della lingua sorgente. Inizialmente, quindi, la nuova traduzione contiene il testo originale, inclusi caratteri speciali, emoji, interruzioni di riga e variabili come `{filename}` o `{value}`. Nulla viene eliminato o sostituito automaticamente.

La nuova lingua viene quindi aggiunta ai progetti di traduzione.

### Interfaccia di traduzione <!-- anchor: translation-interface -->

L’editor mostra due colonne:

- **Colonna sinistra — Sorgente:** mostra il testo originale della lingua selezionata nel campo **Traduci da**. Questa colonna è un riferimento e non può essere modificata. Puoi selezionare parole o frasi e usare %% Ctrl %% + %% C %% per copiare il testo, ad esempio se hai cancellato per errore qualcosa nell’altra colonna. Questa è l’unica operazione consentita in questa colonna.
- **Colonna destra — Traduzione:** contiene il testo del file della lingua di destinazione. Qui puoi scrivere o correggere le traduzioni.

Ogni voce corrisponde alla stessa voce nella lingua sorgente. Le sezioni sono separate per rendere più semplice la navigazione.

Fai clic su una voce per modificarla. Quando necessario, puoi selezionare, copiare e incollare il testo tra le due colonne.

### Importante! <!-- anchor: important -->

- **Mantieni intatti gli elementi speciali**, come `{variabili}`, `\\n`, la punteggiatura e gli altri marcatori di formattazione, quando sono richiesti dal testo originale. Audio-SWARM può usarli: non eliminarli per errore.

#### Puoi lasciare alcune voci non tradotte e riprenderle in seguito facendo clic sul pulsante «Salva».

### Progetti di traduzione <!-- anchor: translation-projects -->

L’elenco dei progetti contiene le lingue che hai creato o su cui stai lavorando.

![Progetti di traduzione](images/translation-project.jpg "align=center caption=alt")

Se lavori su più traduzioni, seleziona dall’elenco il progetto che vuoi modificare. Puoi passare da un progetto all’altro senza creare ogni volta una nuova traduzione.

Le traduzioni vengono salvate nei rispettivi file lingua, quindi ogni progetto rimane separato.

### I tre pulsanti in basso <!-- anchor: the-three-buttons-at-the-bottom -->

**Nuova traduzione**

Crea un nuovo progetto di traduzione. Scegli la lingua sorgente in **Traduci da:** e la lingua di destinazione in **Traduci in:**. Il file della lingua di destinazione viene creato a partire da quello sorgente e registrato come progetto di traduzione.

**Salva traduzione**

Salva la traduzione corrente nel relativo file lingua. Puoi salvare il lavoro in qualsiasi momento, anche se la traduzione è incompleta.

È consigliabile salvare regolarmente durante la traduzione.

**Ricarica GUI**

Ricarica l’interfaccia di Audio-SWARM usando la lingua del progetto di traduzione **attualmente selezionato**.

Questo pulsante è particolarmente utile durante la traduzione perché consente di vedere il risultato nell’applicazione reale, invece di basarsi soltanto sul testo mostrato nell’editor.

Ad esempio:

1. Traduci alcune voci.
2. Fai clic su **Salva traduzione**.
3. Fai clic su **Ricarica GUI**.
4. Audio-SWARM passa all’interfaccia nella lingua che stai traducendo.
5. Controlla menu, pulsanti, schede, etichette e altri elementi per vedere come appaiono nel loro contesto reale.

Questa è un’anteprima dal vivo della traduzione all’interno di Audio-SWARM. Può aiutarti a individuare formulazioni troppo lunghe, poco chiare, errate o inadatte all’interfaccia.

**Importante:** Ricarica GUI cambia la lingua visualizzata da Audio-SWARM. Se la traduzione è incompleta, alcune voci non tradotte possono ancora apparire nella lingua originale. È normale e consente di continuare a usare l’applicazione durante la traduzione. **Non eliminare alcuna voce prima di fare clic su «Salva»!** In caso contrario, alcune parti dell’interfaccia rimarranno senza testo quando farai clic su «Ricarica GUI» nella lingua che stai traducendo.

Puoi tornare a un’altra lingua tramite il meccanismo di selezione/ricaricamento della lingua vicino a «Tema».

### Consigli per i traduttori <!-- anchor: tips-for-translators -->

- Non è necessario tradurre tutto in una sola sessione.
- Salva regolarmente il lavoro.
- Usa Ricarica GUI per controllare le traduzioni nel loro contesto.
- Preferisci formulazioni chiare, naturali e concise, adatte alle interfacce software.
- Evita traduzioni inutilmente lunghe per pulsanti, schede ed etichette.
- Non modificare variabili, marcatori di formattazione o caratteri speciali, a meno che tu non sappia che devono cambiare.
- Se una traduzione appare strana nell’applicazione, torna all’editor, correggila, salva e ricarica di nuovo.

## Inviare la traduzione <!-- anchor: submit-translation -->

#### [Invia la tua traduzione su GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

Se desideri contribuire alla traduzione di Audio-SWARM, puoi inviarmi il file della lingua tradotta.

1. **Individua il file della traduzione.** Apri la cartella di installazione di Audio-SWARM e trova la cartella **`languages`** (visibile accanto a `main.py` e al launcher di Audio-SWARM). Aprila e individua il file che porta il **codice di due lettere della lingua tradotta** (ad esempio `fr` per il francese, `de` per il tedesco, `ja` per il giapponese). A seconda delle impostazioni del sistema operativo, l’estensione `.json` potrebbe non essere visibile.
2. Visita la pagina [Discussioni GitHub di Audio-SWARM](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3. Apri la discussione dedicata all’invio delle traduzioni e allega il file al tuo commento.

Non è necessario modificare il codice sorgente né inviare una pull request.

Se preferisci non rivelare la tua vera identità, puoi usare un account GitHub con uno pseudonimo.

Ogni contributo è benvenuto. Grazie per aiutare a rendere Audio-SWARM disponibile a più persone!

## Tradurre il file della guida <!-- anchor: translate-the-help-file -->

**Copia il file inglese dalla cartella `help`**, traduci il testo e i titoli e salvalo usando il codice corretto della lingua. Mantieni invariati i commenti HTML degli anchor della guida e i riferimenti dell’indice, così i collegamenti alle sezioni continueranno a funzionare. Salva il file in UTF-8.

Non tradurre nomi di file, esempi di codice, identificatori delle impostazioni o nomi di cartelle quando devono corrispondere all’applicazione reale. Mantieni le traduzioni allineate al documento inglese di riferimento e segnala eventuali formulazioni poco chiare o comportamenti non aggiornati. Se manca un file della guida o delle informazioni specifico per una lingua, Audio-SWARM usa il corrispondente documento inglese.

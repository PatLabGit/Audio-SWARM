# Tabang sa Audio-SWARM

-   [Talaan sa mga Sulod](#contents)

**Audio-SWARM**: Audio-Sound Waveform ug makina sa batch remix sa Album/Artwork-cover.

Ang Audio-SWARM naghimo og waveform artwork ug uban pang audio visualization, nagproseso sa artwork sa mga batch, ug makadugtong og artwork sa gisuportahang audio ug video file.

-   **Maghimo og Sound Wave** naghimo og naandan nga mga bar waveform o linear nga sinusoidal wave.
-   **Pabilog nga Waveform** naghimo og pabilog nga bar waveform, radial spectrum, minimalist nga pabilog nga disenyo sa linya, ug pabilog nga sinusoidal wave.
-   **Pangdugtong sa Daghang Artwork** nagpares sa mga naa nang hulagway ngadto sa mga audio file ug nag-embed sa artwork kon gisuportahan.
-   **Poster sa Video** nagpares og mga hulagway sa mga video file ug nagdugtong sa poster artwork sa gisuportahang mga video container.

Ang workspace nga **Format sa output** maoy nagkontrol sa mga format sa hulagway, transparency, solid-color nga background, ug background nga hulagway. Makapagawas ang Audio-SWARM og raster image ug scalable vector artwork. Ang opsiyong **Paghimo og Hulagway Lamang** molaktaw sa pag-embed sa artwork sa audio ug mga file sa hulagway lamang ang himoon.

Magamit ang nahimong artwork isip album cover, waveform artwork nga ibutang sa frame, wall art, ug para sa dagkong pag-imprinta. Nagdepende sa workspace ug mode ang kinatas-ang sukod: ang Maghimo og Sound Wave ug ang mga image resizer motugot og sukod hangtod 12,000 pixels; ang pabilog nga artwork mosuporta hangtod 12,000 × 12,000 pixels.

## Mga Sulod <!-- anchor: contents -->

- [1. What is Audio-SWARM?](#what-is-swarm)
  ├── [Image output](#image-output)
  └── [Embedding artwork and preserving audio](#embedding-artwork-and-preserving-audio)
- [2. Quick start](#quick-start)
  ├── [Mahitungod sliders](#about-sliders)
  └── [Warning about Vertical Flow](#warning-about-vertical-flow)
- [3. Understanding the interface](#interface)
  └── [Format sa output workspace](#output-format-workspace)
- [4. Sound Wave Maker](#sound-wave-maker)
  ├── [Canvas ug Resolusyon](#canvas-resolution)
  ├── [Estilo sa waveform](#waveform-style)
  ├── [Sinusoidal](#sinusoidal)
  ├── [Mga kolor](#colors)
  └── [Format sa output](#output-format)
- [5. Circular Waveform](#circular-waveform)
  ├── [Shared settings](#shared-settings)
  ├── [Mode: Pabilog nga waveform](#mode-circular-waveform)
  ├── [Mode: Radial spectrum](#mode-radial-spectrum)
  ├── [Mode: Minimalist nga pabilog nga waveform](#mode-minimal-circular-waveform)
  ├── [Mode: Sinusoidal nga balud](#mode-sinusoidal-wave)
  └── [Shared colors and output settings](#shared-colors-and-output-settings)
- [6. Bulk Artwork Linker](#bulk-artwork-linker)
  ├── [Image resizing](#image-resizing)
  └── [Audio output](#audio-output)
- [7. Video Poster](#video-poster)
  ├── [Image resizing](#image-resizing-1)
  └── [Video output](#video-output)
- [8. Batch processing and output folders](#batch-output)
- [9. Resolution and performance](#resolution-performance)
- [10. Mga kolor and geometry reference](#colors-geometry)
- [11. Command-line interface](#command-line)
- [12. Troubleshooting](#troubleshooting)
- [13. Languages and contributions](#languages-contributions)
- [14. Audio-SWARM's translation tool](#translation-tool)
  ├── [Creating a translation](#creating-a-translation)
  ├── [Hubad interface](#translation-interface)
  ├── [Important!](#important)
  ├── [Hubad projects](#translation-projects)
  ├── [The three buttons at the bottom](#the-three-buttons-at-the-bottom)
  └── [Tips for translators](#tips-for-translators)
- [15. Submit your translation](#submit-translation)
- [Translate the Tabang file](#translate-the-help-file)

## 1. Unsa ang Audio-SWARM? <!-- anchor: what-is-swarm -->

**Audio-SWARM** naghimo og biswal nga artwork gikan sa mga audio file ug makadugang og mga cover image sa gisuportahang audio ug video format. Mao kini ang mga nag-unang workspace:

-   **Maghimo og Sound Wave** naghimo og naandan nga waveform bar o sinusoidal wave. Naghatag kini og patindog o pahigda nga agos sa kolor, porma sa bar, mga kolor, gradient, ug mga setting sa resolusyon.
-   **Pabilog nga Waveform** naghimo og pabilog nga waveform bar, radial spectrum visualization, minimalist nga pabilog nga disenyo sa linya, ug sinusoidal wave nga gihan-ay libot sa usa ka singsing.
-   **Format sa output** nagkontrol sa format sa hulagway, transparency, solid-color nga background, ug mga hulagway sa background para sa waveform artwork.
-   **Pangdugtong sa Daghang Artwork** nagpares sa mga naa nang hulagway sa mga audio file sa gipiling folder ug nag-embed sa cover artwork kon gisuportahan sa audio format. Ipares ang mga file sumala sa han-ay sa ilang mga filename.
-   **Poster sa Video** nagpares sa mga hulagway sa mga video file ug nagdugtong sa hulagway isip poster artwork kon gisuportahan kini sa video container.
-   **Tabang / Mahitungod / Hubad** naglangkob sa dokumentasyon, impormasyon sa aplikasyon, ug himan sa paghubad (oo, nagbutang gyud ko og himan sa paghubad 😁 ).

### Output sa hulagway <!-- anchor: image-output -->

Gisuportahan sa Maghimo og Sound Wave ug Pabilog nga Waveform ang **PNG, JPG, WEBP, SVG, ug PDF**. Mga vector format ang SVG ug PDF ug mapadayon ang ilang scalability. Gisuportahan sa PNG ang transparency. Dili mosuporta og transparency ang JPG; awtomatikong i-disable ang transparency kon pilion ang JPG. Dili direktang i-embed ang WEBP, SVG, ug PDF isip audio cover art. Kon hangyoon ang pag-embed sa audio artwork gamit ang usa niini nga mga format, mogamit ang Audio-SWARM og kopya nga PNG para sa naka-embed nga cover samtang magpabilin ang gipiling format para sa bulag nga hulagway.

### Pag-embed sa artwork ug pagpreserbar sa audio <!-- anchor: embedding-artwork-and-preserving-audio -->

Kon gisuportahan, i-embed sa Audio-SWARM ang artwork sa bag-ong output copy sa mga audio file nga **MP3, OGG/OGA, FLAC, M4A, ug AIFF/AIF**. Kinahanglan ang opsiyonal nga Python package nga `mutagen` aron ma-embed ang artwork sa OGG/OGA ug AIFF/AIF. Dili ma-embed ang cover artwork sa WAV niini nga workflow, busa tupad sa usag usa i-save ang audio file ug hulagway.

**Lahi ang pagdumala sa Raw AAC:** ibutang sa Audio-SWARM ang orihinal nga AAC audio stream sulod sa M4A container ug maghimo og file nga matapos sa `_with_art.m4a`. Dili i-re-encode o i-resample ang audio stream mismo.

Dili usbon sa Audio-SWARM ang source audio file. Kon maghimo kini og output audio file nga adunay naka-embed nga artwork, kopyahon niini ang orihinal nga encoded audio stream nga walay re-encoding o resampling. Mahimong mogamit og temporaryong analysis copy aron kwentahon ang waveform; papason kini human niana ug dili gamiton isip na-save nga audio output.

## 2. Dali nga pagsugod <!-- anchor: quick-start -->

1.  **Pilia ang imong input.** Sa **Maghimo og Sound Wave** o **Pabilog nga Waveform**, pagpili og usa ka gisuportahang audio file o folder para sa batch processing. Gamita ang Pangitaa o i-drag ug i-drop ang gisuportahang file o folder ngadto sa Audio-SWARM window.
    -   Kinahanglan sa **Pangdugtong sa Daghang Artwork** ang folder nga adunay mga audio file ug artwork image.
    -   Kinahanglan sa **Poster sa Video** ang folder nga adunay mga video file ug kauban nga poster image.
2.  **Pilia ang workspace** para sa buluhaton: Maghimo og Sound Wave, Pabilog nga Waveform, Format sa output, Pangdugtong sa Daghang Artwork, o Poster sa Video.
3.  I-adjust ang mga setting. Kon dili ka sigurado asa magsugod, gamita ang mga default. PNG ang default output sa Maghimo og Sound Wave ug Pabilog nga Waveform. Gamita ang **Format sa output** aron mopili og laing format o mo-configure og background.
4.  Pislita ang button sa paghimo o pagproseso. Bantayi ang status, progress bar, ug log sa ubos. Ang pag-drop og file o folder mopili lamang sa input; dili kini magsugod sa pagproseso.
5.  Kon mahuman ang pagproseso, susiha ang output folder nga gipakita sa log o mensahe sa pagkahuman.

Ang Maghimo og Sound Wave ug Pabilog nga Waveform moproseso sa mga folder nga recursively ug magpreserbar sa istruktura sa source subfolder sa ilang output. Ang Pangdugtong sa Daghang Artwork ug Poster sa Video magpares sa mga file sulod sa gipiling folder gamit ang managlahing lista sa filename nga gi-sort. Dili sila mangagpas kon hain nga hulagway ang para sa usa ka file, busa siguroha nga ang alpabetikong han-ay moresulta sa hustong mga pares.

### Mahitungod sa mga slider <!-- anchor: about-sliders -->

![Sliders can be very precise if you click beside the slider handle](images/beside-cursor.png "align=center caption=alt")

Pilia ang gusto nga value, dayon i-fine-tune kini pinaagi sa pag-klik tupad sa slider handle.

### Pasidaan bahin sa Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on) <!-- anchor: warning-about-vertical-flow -->

![Warning Vertical Flow](images/warning-vertical-flow.png "align=center caption=alt")

Sa **Maghimo og Sound Wave → Estilo sa waveform → Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on)**, mahimong mas dugay kaayo ang pagproseso kon itandi sa ubang opsiyon, ilabi na kon mogamit og daghang kolor nga gradient. Mahimong hinay ang pag-update sa log samtang gi-render ang hulagway. Mas dugay ang dagkong hulagway ug dagkong batch, busa pasagdi nga mahuman ang operasyon sa dili pa sirad-an ang aplikasyon, o adto sa pag-inom og kape.

## 3. Pagsabot sa interface <!-- anchor: interface -->

Gihan-ay ang Audio-SWARM ngadto sa mga workspace sa wala nga panel:

-   **Maghimo og Sound Wave:** linear nga waveform bar o linear nga sinusoidal wave.
-   **Pabilog nga Waveform:** pabilog nga waveform, radial spectrum, minimalist nga pabilog nga waveform, o pabilog nga sinusoidal wave.
-   **Format sa output:** format sa hulagway, transparency, solid nga kolor sa background, ug mga opsiyon sa background image.
-   **Pangdugtong sa Daghang Artwork:** nagpares sa mga image file ug audio file sulod sa usa ka folder.
-   **Poster sa Video:** nagpares sa mga image file ug video file sulod sa usa ka folder.
-   **Tabang / Mahitungod / Hubad:** dokumentasyon, impormasyon sa aplikasyon, ug mga himan sa paghubad.

Ang checkbox nga **Paghimo og Hulagway Lamang** sa sidebar nagsugo sa Maghimo og Sound Wave ug Pabilog nga Waveform nga mohimo og mga image file nga dili mag-embed og artwork sa mga audio file.

### Workspace sa Format sa output <!-- anchor: output-format-workspace -->

-   **Format sa output nga imahe:** pagpili og PNG, JPG, WEBP, SVG, o PDF. Magpabilin nga scalable vector format ang SVG ug PDF.
-   **Transparency:** anaa kini sa mga format nga mosuporta niini. Awtomatikong i-disable sa JPG ang transparency.
-   **Pilia ang kolor sa background:** mopili og solid nga kolor sa background. Naka-lock ang color control samtang gi-enable ang transparency.
-   **Pilia ang hulagway sa background:** mopili og hulagway nga gamiton sa luyo sa waveform. Magamit ang background image sa tanang output format. Para sa pagproseso, i-scale ang working copy sa background image aron dili molapas sa 6,000 pixels ang pinakataas nga kilid niini; dili niini pakunhoran ang output dimensions sa kataposang artwork.
-   **Pun-a (putla):** pun-on ang canvas sa background image, ug i-crop kini kon gikinahanglan.
-   **Tile (pattern):** balik-balikon ang background image sa tibuok canvas.
  Ibutang ang gidaghanon sa mga column, spacing, ug opacity. Ang **Fit rows exactly** mo-adjust sa pattern aron mapuno ang mga row nga walay margin; kon i-off kini, mapreserbar ang proporsiyon sa hulagway ug mahimong adunay nahibiling margin.
-   **Ibilin ang mga hulagway tupad sa audio nga gi-embedan:** gi-enable kini isip default. Kon gi-enable, ibilin ang bulag nga full-resolution nga hulagway human sa malampusong pag-embed sa audio artwork. Kon gi-disable, tangtangon kini human sa malampusong pag-embed. Kon mapakyas ang pag-embed, ibilin gihapon ang bulag nga hulagway.

Uban pang elemento sa interface:

-   **Input path field ug Pangitaa:** pagpili og file o folder para sa aktibong workspace.
-   **Drag and drop:** i-drop ang gisuportahang audio file o folder ngadto sa aplikasyon aron mapili kini. Sa **Format sa output,** kon mag-drop og hulagway, pilion kini isip background image (walay laing butang nga mahimong i-drop).
-   **Language selector:** usbon ang pinulongan sa interface ug i-load ang katugbang nga Tabang document kon anaa. Kon wala ang gihubad nga Tabang document, mobalik ang Audio-SWARM sa English.
-   **Progress bar ug status line:** mopakita sa kasamtangang operasyon ug sa pag-uswag niini.
-   **Log:** magrekord sa mga nakit-ang file, nahimong output, mga pasidaan, ug mga sayop.
-   **Kanselahon:** mohangyo sa aktibong batch nga mohunong. Ang file nga gi-render o gi-encode na mahimong kinahanglan mahuman una ang kasamtangang lakang sa dili pa epektibo ang pagkansela.

Adunay mga setting nga gipaambit. Ilabi na, ang mga kolor, direksiyon sa gradient, output format, transparency, ug mga setting sa background magamit sa Maghimo og Sound Wave ug Pabilog nga Waveform. Makaapekto usab sa mga circular bar mode ang waveform geometry nga gipili sa Maghimo og Sound Wave. Usba ang gipaambit nga mga setting, balik sa workspace nga gusto nimong i-render, ug sugdi didto ang paghimo.

Mas taas ang pipila ka panid kaysa sa window. Gamita ang vertical scrollbar o mouse wheel aron maabot ang mga control nga anaa sa ubos pa sa panid.

## 4. Maghimo og Sound Wave <!-- anchor: sound-wave-maker -->

![Example of a waveform with a vertical gradient](images/sound-wave-maker.png "align=center caption=alt")

Naghimo ang Maghimo og Sound Wave og hulagway gikan sa matag gisuportahang audio file. Gipundok sa mga sub-tab ang mga control sumala sa ilang katuyoan.

Para sa pagproseso sa folder, ibutang ang mga output sa `Waveform_Outputs`, ug sundon sa mga subfolder niini ang istruktura sa source subfolder. Kon gi-enable ang **Paghimo og Hulagway Lamang**, ibutang ang mga hulagway sa `Images_only`. Para sa usa ka input file, ibutang ang output tupad sa source file.

### Canvas ug Resolusyon <!-- anchor: canvas-resolution -->

-   **Mga preset sa canvas:** pagpili og gitakdang gidak-on ug aspect ratio sa canvas. Kon mopili og preset, itakda niini ang gilapdon ug gitas-on.
-   **Limitasyon sa gilapdon sa canvas / Limitasyon sa gitas-on sa canvas:** itakda ang dimensions sa hulagway gikan sa 10 hangtod 12,000 pixels.
-   **Layout sa mapping sa kinatibuk-ang ihap sa mga bar sa grid:** nagkontrol sa gidaghanon sa mga bar, gikan sa 20 hangtod 650. Mas simple ug dili kaayo dasok ang waveform kon mas gamay ang mga bar; mas dasok kini kon mas daghan ang mga bar ug mahimong modugang ang oras sa pagproseso.
-   **Resolusyon sa mga slice sa pagproseso sa gradient:** nagkontrol sa gidaghanon sa mga color slice nga gamiton sa pag-render sa mga gradient, gikan sa 5 hangtod 200. Makahimo og mas hapsay nga mga transisyon ang daghang slice apan mahimong modugang sa oras sa pagproseso, ilabi na sa Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on).
-   **DPI (resolusyon sa pag-imprinta)::** nagtakda sa metadata sa resolusyon sa pag-imprinta sa hulagway. Dili niini usbon ang pixel dimensions. Sa parehas nga pixel dimensions, mas taas nga DPI (resolusyon sa pag-imprinta): nagpasabot og mas gamay nga pisikal nga print.

### Estilo sa waveform <!-- anchor: waveform-style -->

**Direksiyon sa gradient**

-   Ang **Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on)** mo-mapa sa mga kolor sa gradient subay sa gitas-on sa matag bar.
-   Ang **Pahigda nga agos (timeline wave - ang kolor mobalhin gikan sa wala paingon sa tuo)** mo-mapa sa mga kolor subay sa waveform gikan sa wala paingon sa tuo.

**Geometry sa waveform**

-   **Standard nga klasikong mga bar (patag nga rektanggulo ang tumoy):** mga rektanggulong bar nga patag ang mga tumoy.
-   **Hamison nga mga kapsula (hingpit nga lingin nga mga kilid):** mga bar nga lingin ang mga tumoy.
-   **Lollipop:** hiktin nga mga tukog nga adunay lingin nga cap sa matag tumoy.
-   **Hait nga mga tumoy (sama sa pana o lapis):** mga bar nga anam-anam nga nipis paingon sa talinis nga tumoy.
-   **Arrow-Spear (Hiktin nga tukog nga talinis ang tumoy) (Hiktin nga tukog nga talinis ang tumoy):** mga bar nga adunay ulo nga porma og pana.

Ang matag bar nagrepresentar sa amplitude sa audio signal sulod sa mubo nga interval.
Ang gitas-on niini nagpakita sa lebel sa signal; usbon sa geometry setting kon unsaon pagdrowing ang tumoy sa bar.

### Sinusoidal <!-- anchor: sinusoidal -->

Kon pilion ang **Sinusoidal** nga sub-tab, pulihan ang naandan nga mga bar og padayon nga nag-oscillate nga wave. Parehas nga mga setting ang anaa para sa linear ug circular sinusoidal mode, ug dugangan kini og mga control sa ring radius para sa circular mode.

-   **Mga siklo sa oscillation::** nagtakda sa gidaghanon sa kompleto nga wave cycle subay sa linya. Ang magamit nga range kay 1 hangtod 1,000.
-   **Amplitude:** nagkontrol sa gidak-on sa mga oscillation sulod sa magamit nga drawing area.
-   **Compression:** nag-usab sa pag-apod-apod sa mga cycle subay sa linya.
  Ang positibong value nagtigom sa mga cycle paingon sa tunga; ang negatibong value nagtigom niini paingon sa mga tumoy; ang zero nagmintinar sa parehas nga pag-apod-apod.
-   **Porma sa balud::** mopili sa **Sine**, **Triangulo**, **Sawtooth**, o **Kuwadrado**.
-   **Pagkapabilog sa mga tuktok::** nag-usab sa kinaiya sa mga tumoy. Para sa sine wave, ang mas ubos nga value mohimo sa porma nga mas talinis ug ang mas taas nga value mohimo niini nga mas lingin. Para sa ubang wave shape, i-adjust niini ang harmonic character.
-   **Envelope:** nagkontrol kon unsaon pag-usab sa amplitude sa wave subay sa gitas-on niini:
    -   **Sunda ang audio:** mosunod sa amplitude profile sa audio.
    -   **Humok:** mopahapsay sa mga kausaban sa amplitude nga gimaneho sa audio.
    -   **Tin-aw nga matang:** mopataas sa kalainan tali sa hilom ug kusog nga mga bahin sa audio.
    -   **Kampana:** mogamit og audio-driven nga profile nga mas gibug-aton ang tunga.
    -   **Mga sidsid:** mogamit og audio-driven nga profile nga mas gibug-aton ang mga tumoy.
    -   **Fade in:** mogamit og audio-driven nga profile nga mosaka gikan sa sinugdanan.
    -   **Fade out:** mogamit og audio-driven nga profile nga moubos paingon sa kataposan.
    -   **Patag:** mohimo og kanunay nga amplitude ug dili mogamit sa audio signal. Mohimo kini og limpyo ug parehas nga wave ug mapuslanon sa pagsusi sa ubang sinusoidal setting.
-   **Gilapdon sa linya::** nagkontrol sa gibag-on sa gi-render nga linya.

Ang linear nga Sinusoidal mode mogamit sa canvas dimensions, mga kolor, gradient setting, ug mga opsiyon sa Format sa output sa Maghimo og Sound Wave. Kon aktibo ang Sinusoidal sub-tab, ang sinusoidal wave ang i-render imbes nga naandan nga mga bar.

### Mga kolor <!-- anchor: colors -->

Ang Mga kolor sub-tab nagtugot kanimo sa paghimo og gradient o paggamit og usa ka solid nga kolor.

-   **Color nodes:** ang matag Node Color button nagrepresentar sa usa ka color stop.
  I-klik kini aron maablihan ang color picker. Gipakita sa preview bar kon giunsa pagsagol ang gipiling mga kolor.
-   **➕ Idugang ang Color Node:** modugang og laing gradient stop. Mosuporta hangtod 24 ka node.
-   **➖ Kuhaa ang Kataposang Node:** motangtang og color stop. Sa gradient mode, magpabilin ang labing menos duha ka node.
-   **Reverse Color Flow:** balihon ang han-ay sa mga kolor sa gradient.
-   **Enable Solid Patag Color:** mogamit og usa ka gipiling kolor sa tibuok waveform nga walay gradient slicing. Mas paspas kini, ilabi na sa Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on). I-disable niini ang Reverse Color Flow ug gradient-slice processing.

### Format sa output <!-- anchor: output-format -->

Gamita ang bulag nga **Format sa output** workspace aron mopili og PNG, JPG, WEBP, SVG, o PDF, mo-configure sa transparency, ug mopili og solid-color o image nga background. Tan-awa ang paghulagway sa Format sa output sa seksiyon sa interface ug ang gipaambit nga mga setting nga gihulagway ubos sa Pabilog nga Waveform.

## 5. Pabilog nga Waveform <!-- anchor: circular-waveform -->

![Circular Waveform outward --- Geometry style Smooth Capsules](images/circular-waveform.png "align=center caption=alt")

Naghimo ang Pabilog nga Waveform og mga circular visualization gikan sa mga audio file.
Pilia ang usa sa magamit nga mode.

### Gipaambit nga mga setting <!-- anchor: shared-settings -->

-   **Output Size:** nagtakda sa square image dimensions, gikan sa 256 hangtod 12,000 pixels matag kilid.
-   **Rotation:** motuyok sa nahimong artwork gikan sa 0° hangtod 359°.

### Mode: Pabilog nga Waveform <!-- anchor: mode-circular-waveform -->

Nagpakita kini og mga waveform bar nga gihan-ay libot sa usa ka lingin.

-   **Sulod nga radius:** nagkontrol sa gidak-on sa walay sulod nga luna sa tunga.
-   **Paingon sa gawas / Paingon sa sulod:** nagtino kon ang mga bar molugway palayo sa circular baseline, paingon sa tunga, o sa duha ka direksiyon. Kinahanglan magpabilin nga napili ang labing menos usa ka direksiyon.
-   **Waveform geometry:** mogamit sa geometry nga gipili sa Maghimo og Sound Wave → Estilo sa waveform.

### Mode: Radial spectrum <!-- anchor: mode-radial-spectrum -->

Nagpakita kini sa kusog sa mga frequency sa audio isip radial bar nga gihan-ay libot sa usa ka lingin.

-   **Sulod nga radius:** nagkontrol sa gidak-on sa sentrong ablihanan.
-   **Mga frequency band:** nagtakda sa gidaghanon sa frequency band nga ipakita libot sa lingin.
-   **Sensitibidad:** nagkontrol sa biswal nga kusog sa mga spectrum bar.
-   **Paingon sa gawas / Paingon sa sulod:** nagtino sa direksiyon diin molugway ang mga bar.

### Mode: Minimalist nga Pabilog nga Waveform <!-- anchor: mode-minimal-circular-waveform -->

Nagdrowing kini og padayon nga linya libot sa lingin imbes nga tagsa-tagsa nga bar.

-   **Batakang radius:** nagkontrol sa batakang radius sa pabilog nga linya.
-   **Amplitude sa wave:** nagkontrol kon unsa kalayo molihok ang linya gikan sa batakang radius niini.
-   **Gilapdon sa linya:** nagkontrol sa gibag-on sa linya.

Dili gamiton niini nga mode ang waveform geometry selector o ang mga control sa direksiyon nga Paingon sa sulod/Paingon sa gawas.

### Mode: Sinusoidal nga balud <!-- anchor: mode-sinusoidal-wave -->

Nagdrowing kini og padayon nga sinusoidal wave libot sa usa ka singsing. Gigamit niini ang samang mga control nga **Mga siklo sa oscillation:**, **Amplitude:**, **Compression:**, **Porma sa balud:**, **Pagkapabilog sa mga tuktok:**, **Envelope:**, ug **Gilapdon sa linya:** nga gihulagway sa seksiyon nga Maghimo og Sound Wave → Sinusoidal.

-   **Sulod nga radius:** nagtakda sa sulod nga utlanan sa singsing.
-   **Gawas nga radius:** nagtakda sa gawas nga utlanan sa singsing.

Gigamit sa sinusoidal wave ang circular canvas size, rotation, mga kolor, gradient setting, ug mga opsiyon sa Format sa output.

### Gipaambit nga mga kolor ug setting sa output  <!-- anchor: shared-colors-and-output-settings -->

Gipaambit sa Pabilog nga Waveform sa Maghimo og Sound Wave ang color node, direksiyon sa gradient, output format, transparency, mga setting sa background, DPI (resolusyon sa pag-imprinta):, ug gusto sa pag-embed sa artwork. Makaapekto usab sa paagi sa pagbutang sa mga kolor sa gradient sa circular artwork ang mga setting nga Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on) ug Pahigda nga agos (timeline wave - ang kolor mobalhin gikan sa wala paingon sa tuo) sa Maghimo og Sound Wave → Estilo sa waveform.

Para sa pagproseso sa folder, ibutang ang mga output sa `Circular_Waveform_Outputs`, ug sundon sa mga subfolder niini ang istruktura sa source subfolder.
Kon gi-enable ang **Paghimo og Hulagway Lamang**, ibutang ang mga hulagway sa `Images_only`. Lahi-lahi nga filename suffix ang gamiton sa nagkalainlaing circular mode.

## 6. Pangdugtong sa Daghang Artwork <!-- anchor: bulk-artwork-linker -->

Ipares sa Pangdugtong sa Daghang Artwork ang gisuportahang mga audio file (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) ug mga hulagway nga **PNG, JPG, o JPEG** sulod sa gipiling folder.

I-sort niini nga bulag ang mga lista sa audio ug image filename, dayon ipares ang mga file sumala sa ilang posisyon sa maong mga lista. Usba ang mga filename aron motakdo ang alpabetikong han-ay sa mga pares nga imong gusto sa dili pa magsugod. Ang tool mosusi lamang sa pinakaibabaw nga lebel sa gipiling folder, dili sa mga subfolder niini. Kon magkalahi ang gidaghanon sa audio ug image file, iproseso lamang niini ang mga kompleto nga pares nga anaa ug magrekord og pasidaan.

### Pag-usab sa gidak-on sa hulagway <!-- anchor: image-resizing -->

Ang opsiyonal nga resizer makagamit og preset o custom nga gilapdon ug gitas-on gikan sa 10 hangtod 12,000 pixels. Kon gi-enable ang pagpreserbar sa aspect ratio, ipahaom ang hulagway sulod sa target canvas ug mahimong dugangan kini og padding. Kon gi-disable ang pagpreserbar sa aspect ratio, i-stretch ang hulagway ngadto sa eksaktong target dimensions. Kinahanglan ang Pillow para sa pag-usab sa gidak-on; kon wala ang Pillow, gamiton ang orihinal nga hulagway.

### Audio output <!-- anchor: audio-output -->

Ang mga output nga MP3, OGG/OGA, FLAC, M4A, ug AIFF/AIF isulat isip bag-ong mga file nga adunay `_with_art` sa ngalan kon gisuportahan ang pag-embed. Ibutang ang raw AAC input sulod sa M4A container nga wala usba ang AAC audio stream. Dili magtipig ang WAV og naka-embed nga cover art niini nga workflow, busa tupad sa usag usa i-save ang audio ug hulagway. Kinahanglan ang Mutagen para sa pag-embed sa artwork sa OGG/OGA ug AIFF/AIF.

**Dili gayod i-re-encode, i-reprocess, i-transform, o usbon sa laing paagi sa Audio-SWARM ang orihinal nga audio stream.** Direktang kopya sa orihinal nga audio data ang audio output, ug idugang lamang ang artwork nga bulag kon gisuportahan ang pag-embed. Walay mawala nga kalidad sa audio tungod sa re-encoding kay walay re-encoding nga mahitabo.

Ibutang ang mga resulta sa `Merged_Tracks_Outputs`.

## 7. Poster sa Video <!-- anchor: video-poster -->

Ipares sa Poster sa Video ang mga video file ug kauban nga artwork image ug idugtong ang hulagway sa video isip poster artwork.

Ang gisuportahang mga video container mao ang **MP4, M4V, MOV, ug MKV**. Ang gisuportahang kauban nga mga hulagway mao ang PNG, JPG, ug JPEG. Ipares sa tool ang managlahing gi-sort nga lista sa video ug image filename sumala sa posisyon, busa usba ang mga filename kon gikinahanglan aron motakdo ang alpabetikong han-ay sa gituyo nga mga pares. Iproseso lamang niini ang pinakaibabaw nga lebel sa gipiling folder ug dili kini mangita sa mga subfolder. Kon magkalahi ang gidaghanon sa duha ka lista, iproseso lamang ang mga kompleto nga pares nga anaa ug irekord ang pasidaan.

### Pag-usab sa gidak-on sa hulagway <!-- anchor: image-resizing-1 -->

Ang opsiyonal nga resizer mogamit sa samang preset ug custom-dimension control sa Pangdugtong sa Daghang Artwork. Mahimong itakda ang gilapdon ug gitas-on gikan sa 10 hangtod 12,000 pixels. Kon gi-enable ang pagpreserbar sa aspect ratio, ipahaom ang hulagway sulod sa target canvas; kon dili, i-stretch kini ngadto sa eksaktong dimensions.

### Video output <!-- anchor: video-output -->

Ibutang ang mga resulta sa `Video_Poster_Outputs`. Kopyahon ang video ug audio stream nga walay re-encoding; idugtong ang poster image sa output container.

## 8. Pagproseso sa batch ug mga output folder <!-- anchor: batch-output -->

Ang Maghimo og Sound Wave ug Pabilog nga Waveform moproseso sa mga folder nga recursively.
Mopreserbar ang ilang mga output folder sa source subfolder tree, busa dili magbangga ang parehas og ngalan nga mga file gikan sa nagkalainlaing source folder. Ang Pangdugtong sa Daghang Artwork ug Poster sa Video moproseso lamang sa pinakaibabaw nga lebel sa gipiling folder.

-   Maghimo og Sound Wave: `Waveform_Outputs`
-   Pabilog nga Waveform: `Circular_Waveform_Outputs`
-   Pangdugtong sa Daghang Artwork: `Merged_Tracks_Outputs`
-   Poster sa Video: `Video_Poster_Outputs`
-   Paghimo lang og hulagway: `Images_only`

Para sa usa ka audio file sa Maghimo og Sound Wave o Pabilog nga Waveform, ibutang ang output tupad sa source file. Sa dili pa magpadagan og dakong batch, susiha ang gipiling folder ug lokasyon sa output. Mahimong ilisan sa pagpadagan pag-usab sa samang buluhaton ang kasamtangang output nga parehas og ngalan. Pagtipig og backup sa importanteng mga file ug likayi ang pagbutang og walay kalabotang input file sulod sa nahimong output folder.

## 9. Resolusyon ug performance <!-- anchor: resolution-performance -->

Ang gilapdon ug gitas-on sa canvas maoy magtakda sa dimensions sa hulagway sa pixels. Ang Maghimo og Sound Wave ug mga image resizer motugot og dimensions gikan sa 10 hangtod 12,000 pixels.
Ang circular artwork mogamit og square canvas gikan sa 256 hangtod 12,000 pixels matag kilid. Ang DPI (resolusyon sa pag-imprinta): nagkontrol sa metadata sa resolusyon sa pag-imprinta ug dili niini usbon ang pixel dimensions.

Mas daghang memory ug oras sa pagproseso ang gikinahanglan sa dagkong hulagway ug mas dagko usab ang ilang file. Mas daghang bar ang mahimo kon mas taas ang ihap sa bar ug mahimong mas hiktin ang matag bar. Ang resolusyon sa gradient slice nagkontrol sa gidaghanon sa managlahi nga lakang sa kolor nga gigamit sa sliced gradient style; makahimo og mas hapsay nga transisyon ang daghang slice apan mahimong mas dugay kini.

Likayan sa Solid Patag Color ang gradient-slice processing. Para sa unang pagsulay, gamita ang kasarangang gidak-on sa hulagway ug gamay nga gidaghanon sa input file sa dili pa mag-render og dako kaayong batch.

## 10. Pakisayran sa mga kolor ug geometry <!-- anchor: colors-geometry -->

-   **Standard nga klasikong mga bar (patag nga rektanggulo ang tumoy) / Rectangle:** naandan nga mga bar nga patag ang mga tumoy.
-   **Hamison nga mga kapsula (hingpit nga lingin nga mga kilid):** mga bar nga lingin ang mga tumoy.
-   **Lollipop:** hiktin nga tukog nga adunay lingin nga cap sa tumoy niini.
-   **Hait nga mga tumoy (sama sa pana o lapis):** anam-anam nga nipis ang mga bar paingon sa talinis nga triangular nga tumoy.
-   **Arrow-Spear (Hiktin nga tukog nga talinis ang tumoy):** mga tukog nga adunay klarong ulo nga sama sa pana.

Gamita ang **Patindog nga agos (peak meter - ang kolor mausab sumala sa gitas-on)** kon gusto nimo nga mausab ang kolor subay sa gitas-on sa matag bar. Gamita ang **Pahigda nga agos (timeline wave - ang kolor mobalhin gikan sa wala paingon sa tuo)** kon gusto nimo nga molihok ang gradient gikan sa usa ka kilid sa waveform ngadto sa pikas. Usa ra ka kolor ang gamiton sa **Solid Patag Color** ug likayan niini ang gradient-slice processing. Ang color node maoy magtakda sa mga gradient stop; gipakita sa preview ang ilang han-ay.

## 11. Command-line interface <!-- anchor: command-line -->

Naglakip ang Audio-SWARM og command-line interface nga mogamit sa samang processing core sa desktop application. Dili niini ablihan ang graphical interface.

Pagpadagan sa mga command gikan sa direktoryo sa proyekto sa Audio-SWARM:

`python3 -m app.cli --help`

Mga magamit nga command:

-   Ang `waveform` mo-render og naandang waveform image gikan sa audio file o folder.
-   Ang `circular` mo-render og circular waveform, radial spectrum, o minimalist nga circular visualization.
-   Ang `sinusoidal` mo-render og linear o circular sinusoidal wave.
-   Ang `artwork` mo-embed og artwork sa mga audio track sulod sa usa ka folder.
-   Ang `languages` maglista sa mga language code nga magamit sa CLI.

Mga pananglitan:
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```
Gamita ang `--lang` aron mopili sa pinulongan para sa mga mensahe sa CLI ug ang `--quiet` aron pugngan ang naandang mga mensahe sa pag-uswag. Aron makita ang tanang opsiyon para sa usa ka command, idugang ang `--help`, pananglitan:

`python3 -m app.cli sinusoidal --help`

## 12. Pagsulbad sa mga problema <!-- anchor: troubleshooting -->

-   **Walay nakitang file:** kumpirmaha nga husto ang path ug adunay sulod kini nga gisuportahang tipo sa file para sa gipiling workspace.
-   **Nawalang artwork o dili kompleto nga pagpares:** ang Pangdugtong sa Daghang Artwork ug Poster sa Video magpares sa managlahing gi-sort nga lista sumala sa posisyon. Susiha ang mga filename ug ang gidaghanon sa mga file sa matag lista.
-   **Wala damhang lokasyon sa output:** susiha ang mensahe sa pagkahuman ug ang ngalan sa output folder sa workspace.
-   **Napulihan ang usa ka file:** mahimong parehas ang mga ngalan sa output sa miaging pagpadagan. I-backup ang mga resulta o ibalhin kini sa dili pa usbon ang batch.
-   **Napakyas ang pag-embed:** susiha ang application log ug pamatud-i nga na-install ang FFmpeg ug mabasa niini ang source file. Nagkinahanglan usab og Mutagen ang pipila ka audio format.
-   **Hinay ang rendering o taas ang paggamit sa memory:** pakunhora ang pixel dimensions, pakunhora ang gidak-on sa batch, o gamita ang mas gamay nga gidaghanon sa bar ug gradient slice.
-   **Wala ang Tabang sa usa ka pinulongan:** mobalik ang Audio-SWARM sa `help/en.md` kon dili magamit ang Tabang file sa gipiling pinulongan.

Kon magpadayon ang problema, tipigi ang teksto sa log ug timan-i ang gipiling workspace, mode, file format, ug mga setting kon ireport kini.

## 13. Mga pinulongan ug kontribusyon <!-- anchor: languages-contributions -->

Gitipigan isip JSON file sa `languages/` ang mga hubad sa interface. Markdown file ang mga Tabang document sa `help/`, ug Markdown file usab ang mga Mahitungod document sa `about/`. Gigamit sa JSON ug Markdown file ang language code isip filename, pananglitan `en.md` = English, `fr.md` = French, o `ja.md` = Japanese.

Mahimo kang motampo og hubad direkta sa user interface sa Audio-SWARM, sulod sa 📘 Tabang / Mahitungod / Hubad / Translate -> Hubad's tab.

## 14. Himas sa paghubad sa Audio-SWARM <!-- anchor: translation-tool -->

[Submit your translation on GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

Gitugotan sa Hubad tool nga hubaron nimo ang Audio-SWARM ngadto sa laing pinulongan, o tul-iron ang kasamtangang hubad, direkta gikan sa aplikasyon. Gitugotan ka usab niini nga masusi dayon kon sobra ba kahaba ang gihubad nga function. Dili na nimo kinahanglan usbon ang JSON file pinaagi sa kamot.

![The translation tool inside Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Paghimo og hubad <!-- anchor: creating-a-translation -->

I-klik ang **Bag-ong Hubad** aron makahimo og translation project.

Mogawas ang usa ka dialog nga adunay duha ka language selector:

![Create a new translation](images/new-translation.jpg "align=center caption=alt")

-   **Hubaron gikan sa:** Ang orihinal nga pinulongan nga gusto nimong hubaron gikan niini. Girekomenda ang English, apan mahimo kang mopili og laing pinulongan.
  Kini nga lista naglangkob lamang sa mga pinulongan nga adunay nang hubad sa Audio-SWARM.
-   **Hubaron ngadto sa:** Ang pinulongan nga gusto nimong hubaron niini. Naglangkob ang lista sa 172 ka pinulongan nga anaa sa language dictionary. Gigamit nako ang ISO 639-1 (duha-ka-letrang language code) para sa lista sa pinulongan sa Audio-SWARM. Usa ra ang eksepsiyon: dili opisyal nga ISO 639-1 language code ang `tw`. Gigamit nako kini isip custom code para sa Traditional Chinese, imbes nga zh-TW o zh-Hant. Para sa kayano, gipabilin nako ang sistema sa duha-ka-letrang code para sa lista sa pinulongan ug wala gigamit ang tulo-ka-letrang code sama sa `pcm`.

Human mapili ang duha ka pinulongan, i-klik ang **OK** aron makahimo sa hubad.

Mohimo ang Audio-SWARM og bag-ong language file base sa kopya sa gipiling source language. Nagpasabot kini nga sa sinugdan, anaa sa bag-ong hubad ang orihinal nga teksto, lakip ang mga espesyal nga karakter, emoji, line break, ug mga variable sama sa `{filename}` o `{value}`. Walay awtomatikong tangtangon o ilisan.

Dayon idugang ang bag-ong pinulongan sa imong mga translation project.

### Interface sa paghubad <!-- anchor: translation-interface -->

Nagpakita ang editor og duha ka column:

-   **Left column --- Source:** Nagpakita sa orihinal nga teksto gikan sa pinulongan nga gipili sa field nga **Translate from**. Pakisayran kini nimo ug dili kini mausab. Makapili ka og mga pulong o sentence ug mogamit sa %% Ctrl %% + %% C %% aron kopyahon ang teksto kon aksidente nimong napapas sa pikas column ang butang nga dili unta tangtangon. Apan kana ra ang mahimo nimo niini nga column.

-   **Right column --- Hubad:** Ang teksto gikan sa imong target language file. Dinhi nimo isulat o tul-iron ang imong mga hubad.

Katumbas sa samang entry sa source language ang matag entry.
Gibulag ang mga seksiyon aron mas sayon ang pag-navigate sa teksto.

I-klik ang usa ka translation entry aron usbon kini. Mahimo kang mopili, mokopya, ug mopaste og teksto tali sa duha ka column kon gikinahanglan.

### Importante! <!-- anchor: important -->

-   **Ibilin nga wala mausab ang mga espesyal nga elemento sama sa `{variables}`, `\\n`, punctuation, ug uban pang formatting marker** kon gikinahanglan kini sa orihinal nga teksto. Mahimong gamiton kini sa Audio-SWARM ug dili kini angay nga matangtang nga wala tuyoa.

#### Mahimo nimong ibilin nga wala mahubad ang mga entry ug balikan kini unya pinaagi sa pag-klik sa button nga "Save".

### Mga translation project <!-- anchor: translation-projects -->

Ang lista sa proyekto naglangkob sa mga pinulongan nga imong gihimo o karon gitrabahoan.

![Hubad projects](images/translation-project.jpg "align=center caption=alt")

Kon nagtrabaho ka sa daghang hubad, pilia sa lista sa proyekto ang pinulongan nga gusto nimong usbon. Mahimo kang mobalhin tali sa mga proyekto nga dili kinahanglan maghimo og bag-ong hubad matag higayon.

I-save ang imong mga hubad sa tagsa-tagsa nilang language file, busa bulag ang matag proyekto.

### Ang tulo ka button sa ubos <!-- anchor: the-three-buttons-at-the-bottom -->

**Bag-ong Hubad**

Mohimo og bag-ong translation project. Pilia ang source language sa **Hubaron gikan sa:** ug ang destinasyon nga pinulongan sa **Hubaron ngadto sa:**.
Gihimo ang destination language file gikan sa source language file ug irehistro kini isip translation project.

**I-save ang Hubad**

I-save ang imong kasamtangang hubad sa language file niini. Mahimo nimong i-save ang imong trabaho bisan kanus-a, bisan dili pa kompleto ang hubad.

Girekomenda nga kanunay kang mo-save samtang naghubad.

**I-reload ang GUI**

I-reload ang interface sa Audio-SWARM gamit ang pinulongan sa translation project nga **karon gipili.**

Ilabi nang mapuslanon kini nga button samtang naghubad kay makita nimo ang imong trabaho sulod sa aktuwal nga aplikasyon, imbes nga mosalig lamang sa teksto nga gipakita sa editor.

Pananglitan, mahimo nimo:

1.  Hubara ang pipila ka entry.
2.  I-klik ang **I-save ang Hubad**.
3.  I-klik ang **I-reload ang GUI**.
4.  Ilisan sa Audio-SWARM ang interface ngadto sa pinulongan nga imong gihubad.
5.  Susiha ang mga menu, button, tab, label, ug uban pang elemento sa interface aron makita kon unsa ang hitsura sa imong mga hubad sa ilang aktuwal nga konteksto.

Live preview kini sa imong hubad sulod sa Audio-SWARM. Makatabang kini sa pag-ila sa mga pulong nga sobra kahaba, dili klaro, sayop, o dili angay sa interface.

**Importante:** Usbon sa I-reload ang GUI ang pinulongan nga gipakita karon sa Audio-SWARM. Kon dili pa kompleto ang imong hubad, mahimong makita gihapon ang wala mahubad nga mga entry sa orihinal nga pinulongan. Normal kini ug nagtugot kanimo nga magpadayon sa paggamit sa aplikasyon samtang naghubad. **Ayaw tangtanga ang bisan unsang entry sa dili pa mo-klik sa "Save"!** Kon buhaton nimo kini, adunay mga bahin sa GUI nga walay teksto kon i-klik nimo ang "Reload the GUI" sa pinulongan nga imong gihubad.

Mahimo kang mobalik sa laing pinulongan pinaagi sa language selection/reload mechanism duol sa "Theme".

### Mga tip para sa mga maghuhubad <!-- anchor: tips-for-translators -->

-   Dili nimo kinahanglan hubaron ang tanan sulod sa usa ka sesyon.
-   I-save kanunay ang imong trabaho.
-   Gamita ang I-reload ang GUI aron masusi ang imong mga hubad sa ilang konteksto.
-   Pilia ang klaro, natural, ug mubo nga mga pulong nga angay sa software interface.
-   Likayi ang dili kinahanglang taas nga hubad para sa mga button, tab, ug label.
-   Ayaw usba ang mga variable, formatting marker, o espesyal nga karakter gawas kon nahibalo ka nga kinahanglan gyod kining usbon.
-   Kon katingad-an ang hitsura sa usa ka hubad sa aplikasyon, balik sa editor, tul-ira kini, i-save, ug i-reload pag-usab.

## [Isumite ang imong hubad](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

Kon gusto nimong motampo sa Audio-SWARM pinaagi sa imong hubad, mahimo nimong ipadala kanako ang imong gihubad nga language file.

1.  **Pangitaa ang imong translation file.** Ablihi ang installation folder sa Audio-SWARM ug pangitaa ang folder nga **`languages`** (makita kini tupad sa `main.py` ug sa Audio-SWARM launcher). Ablihi kini ug pangitaa ang file nga adunay **duha-ka-letrang code sa pinulongan nga imong gihubad** (pananglitan, `fr` para sa French, `de` para sa German, `ja` para sa Japanese). Mahimong dili makita ang mga extension sa file sama sa `.json`, depende sa setting sa imong operating system.
2.  Bisitaha ang [**Audio-SWARM GitHub Discussions page**](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3.  Ablihi ang discussion para sa pagsumite sa hubad ug i-attach ang imong file sa imong comment.

Dili nimo kinahanglan usbon ang source code o magsumite og pull request.

Mahimo kang mogamit og pseudonymous nga GitHub account kon mas gusto nimo nga dili ipadayag ang imong tinuod nga identidad.

Welcome ang tanang kontribusyon. Salamat sa pagtabang nga mahimong magamit ang Audio-SWARM sa mas daghang tawo!

Salamat sa pagtabang nga mahimong magamit ang Audio-SWARM sa mas daghang tawo.

## Hubara ang Tabang file <!-- anchor: translate-the-help-file -->

**kopyaha ang English file gikan sa `help` folder**, hubara ang prose ug mga heading niini, ug i-save gamit ang hustong language code. Ibilin nga wala mausab ang Tabang HTML anchor comment ug mga target sa table of contents aron magpadayon sa pagtrabaho ang mga link sa seksiyon. I-save isip UTF-8!

Ayaw hubara ang mga filename, code example, setting identifier, o ngalan sa folder kon kinahanglan kining motakdo sa aktuwal nga aplikasyon. Ipadayon nga nahiuyon ang mga hubad sa English master ug ireport ang dili klarong mga pulong o karaan nang pamatasan. Kon wala ang Tabang o Mahitungod file para sa usa ka pinulongan, mobalik ang Audio-SWARM sa katugbang nga dokumento sa English.

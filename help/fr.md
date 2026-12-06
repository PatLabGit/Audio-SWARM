# Aide d’Audio-SWARM

-   [Table des matières](#contents)

**Audio-SWARM** : Générateur en lot de formes d’onde audio et de pochettes d’album.

Audio-SWARM crée des illustrations de formes d’onde et d’autres visualisations audio, traite des illustrations par lots et peut associer des illustrations à des fichiers audio et vidéo pris en charge.

-   **Créateur de formes d’onde** crée des formes d’onde classiques en barres ou des ondes sinusoïdales linéaires.
-   **Onde circulaire** crée des formes d’onde circulaires en barres, des spectres radiaux, des tracés circulaires minimalistes et des ondes sinusoïdales circulaires.
-   **Association des pochettes** associe des images existantes à des fichiers audio et intègre les illustrations lorsque le format le permet.
-   **Affiche vidéo** associe des images à des fichiers vidéo et ajoute une illustration d’affiche aux conteneurs vidéo pris en charge.

L’espace de travail **Format de sortie** contrôle les formats d’image, la transparence, les arrière-plans de couleur unie et les images d’arrière-plan. Audio-SWARM peut exporter des images matricielles et des illustrations vectorielles redimensionnables. L’option **Générer uniquement des images** ignore l’intégration des illustrations dans les fichiers audio et crée uniquement des fichiers image.

Les illustrations générées peuvent servir de pochettes d’album, d’illustrations de formes d’onde encadrées, de décorations murales et d’impressions grand format. Les dimensions maximales dépendent de l’espace de travail et du mode : Créateur de formes d’onde et les outils de redimensionnement des illustrations acceptent des dimensions allant jusqu’à 12 000 pixels ; les illustrations circulaires peuvent atteindre 12 000 × 12 000 pixels.

## Table des matières <!-- anchor: contents -->

- [1. Qu’est-ce que Audio-SWARM ?](#what-is-swarm)
  ├── [Sortie des images](#image-output)
  └── [Intégration des illustrations et préservation de l’audio](#embedding-artwork-and-preserving-audio)
- [2. Démarrage rapide](#quick-start)
  ├── [À propos des curseurs](#about-sliders)
  └── [Avertissement concernant Dégradé vertical](#warning-about-vertical-flow)
- [3. Comprendre l’interface](#interface)
  └── [Espace de travail Format de sortie](#output-format-workspace)
- [4. Créateur de formes d’onde](#sound-wave-maker)
  ├── [Format et résolution](#canvas-resolution)
  ├── [Style de l’onde](#waveform-style)
  ├── [Sinusoïdal](#sinusoidal)
  ├── [Couleurs](#colors)
  └── [Format de sortie](#output-format)
- [5. Onde circulaire](#circular-waveform)
  ├── [Réglages communs](#shared-settings)
  ├── [Mode : Onde circulaire](#mode-circular-waveform)
  ├── [Mode : Spectre radial](#mode-radial-spectrum)
  ├── [Mode : Onde circulaire minimaliste](#mode-minimal-circular-waveform)
  ├── [Mode : Onde sinusoïdale](#mode-sinusoidal-wave)
  └── [Couleurs et réglages de sortie partagés](#shared-colors-and-output-settings)
- [6. Association des pochettes](#bulk-artwork-linker)
  ├── [Redimensionnement des images](#image-resizing)
  └── [Sortie audio](#audio-output)
- [7. Affiche vidéo](#video-poster)
  ├── [Redimensionnement des images](#image-resizing-1)
  └── [Sortie vidéo](#video-output)
- [8. Traitement par lots et dossiers de sortie](#batch-output)
- [9. Résolution et performances](#resolution-performance)
- [10. Référence des couleurs et des géométries](#colors-geometry)
- [11. Interface en ligne de commande](#command-line)
- [12. Dépannage](#troubleshooting)
- [13. Langues et contributions](#languages-contributions)
- [14. Outil de traduction d’Audio-SWARM](#translation-tool)
  ├── [Créer une traduction](#creating-a-translation)
  ├── [Interface de traduction](#translation-interface)
  ├── [Important !](#important)
  ├── [Projets de traduction](#translation-projects)
  ├── [Les trois boutons du bas](#the-three-buttons-at-the-bottom)
  └── [Conseils aux traducteurs](#tips-for-translators)
- [15. Envoyer votre traduction](#submit-translation)
- [Traduire le fichier Aide](#translate-the-help-file)

## 1. Qu’est-ce que Audio-SWARM ? <!-- anchor: what-is-swarm -->

**Audio-SWARM** crée des illustrations visuelles à partir de fichiers audio et peut ajouter des images de couverture aux formats audio et vidéo pris en charge. Ses principaux espaces de travail sont les suivants :

-   **Créateur de formes d’onde** crée des formes d’onde classiques en barres ou une onde sinusoïdale. Il propose des flux de couleurs verticaux ou horizontaux, des géométries de barres, des couleurs, des dégradés et des réglages de résolution.
-   **Onde circulaire** crée des formes d’onde circulaires en barres, des visualisations de spectre radial, des tracés circulaires minimalistes et des ondes sinusoïdales disposées autour d’un anneau.
-   **Format de sortie** contrôle le format des images, la transparence, les arrière-plans de couleur unie et les images d’arrière-plan des illustrations de formes d’onde.
-   **Association des pochettes** associe les images existantes aux fichiers audio du dossier sélectionné et intègre les pochettes lorsque le format audio le permet. Les fichiers sont associés selon l’ordre alphabétique de leurs noms.
-   **Affiche vidéo** associe les images existantes aux fichiers vidéo et ajoute l’image comme illustration d’affiche lorsque le conteneur vidéo le permet.
-   **Aide / À propos / Traduire** regroupe la documentation, les informations sur l’application et l’outil de traduction (oui, j’ai bien ajouté un outil de traduction 😁).

### Sortie des images <!-- anchor: image-output -->

Créateur de formes d’onde et Onde circulaire prennent en charge les formats **PNG, JPG, WEBP, SVG et PDF**. SVG et PDF sont des formats vectoriels qui restent redimensionnables. PNG prend en charge la transparence. JPG ne la prend pas en charge ; sélectionner JPG désactive automatiquement l’option de transparence. WEBP, SVG et PDF ne sont pas intégrés directement comme pochettes audio. Lorsque l’intégration d’une illustration audio est demandée avec l’un de ces formats, Audio-SWARM utilise une copie PNG pour la pochette intégrée tout en conservant le format sélectionné pour l’image autonome.

### Intégration des illustrations et préservation de l’audio <!-- anchor: embedding-artwork-and-preserving-audio -->

Lorsque le format le permet, Audio-SWARM intègre les illustrations dans une nouvelle copie de sortie des fichiers audio **MP3, OGG/OGA, FLAC, M4A et AIFF/AIF**. L’intégration des illustrations aux fichiers OGG/OGA et AIFF/AIF nécessite le paquet Python facultatif `mutagen`. Dans ce processus, les fichiers WAV ne permettent pas l’intégration d’une pochette ; le fichier audio et l’image sont donc enregistrés côte à côte.

**Le AAC brut est traité séparément :** Audio-SWARM place le flux audio AAC d’origine dans un conteneur M4A et crée un fichier se terminant par `_with_art.m4a`. Le flux audio lui-même n’est ni réencodé ni rééchantillonné.

Audio-SWARM ne modifie pas le fichier audio source. Lorsqu’il crée un fichier audio de sortie avec une illustration intégrée, il copie le flux audio encodé d’origine sans le réencoder ni le rééchantillonner. Une copie temporaire destinée à l’analyse peut être utilisée pour calculer la forme d’onde ; elle est supprimée ensuite et n’est pas utilisée comme fichier audio de sortie.

## 2. Démarrage rapide <!-- anchor: quick-start -->

1.  **Choisissez votre entrée.** Dans **Créateur de formes d’onde** ou **Onde circulaire**, sélectionnez un fichier audio pris en charge ou un dossier pour le traitement par lots. Utilisez Parcourir ou faites glisser un fichier ou un dossier pris en charge sur la fenêtre Audio-SWARM.
    -   **Association des pochettes** nécessite un dossier contenant des fichiers audio et des images d’illustration.
    -   **Affiche vidéo** nécessite un dossier contenant des fichiers vidéo et leurs images d’affiche.
2.  **Sélectionnez l’espace de travail** correspondant à la tâche : Créateur de formes d’onde, Onde circulaire, Format de sortie, Association des pochettes ou Affiche vidéo.
3.  Ajustez les réglages. Si vous ne savez pas par où commencer, conservez les valeurs par défaut. Créateur de formes d’onde et Onde circulaire utilisent PNG par défaut. Utilisez **Format de sortie** pour choisir un autre format ou configurer un arrière-plan.
4.  Cliquez sur le bouton de génération ou de traitement. Suivez l’état, la barre de progression et le journal en bas de la fenêtre. Le glisser-déposer sélectionne uniquement l’entrée ; il ne lance pas le traitement.
5.  Une fois le traitement terminé, vérifiez le dossier de sortie indiqué dans le journal ou le message de fin.

Créateur de formes d’onde et Onde circulaire parcourent les dossiers récursivement et reproduisent la structure des sous-dossiers sources dans leur sortie. Association des pochettes et Affiche vidéo associent les fichiers du dossier sélectionné à partir de listes de noms triées séparément. Ils ne devinent pas quelle image correspond à quel fichier : vérifiez donc que l’ordre alphabétique produit les associations souhaitées.

### À propos des curseurs <!-- anchor: about-sliders -->

![Les curseurs peuvent être très précis si vous cliquez à côté de la poignée](images/beside-cursor.png "align=center caption=alt")

Choisissez la valeur souhaitée, puis affinez-la en cliquant à côté de la poignée du curseur.

### Avertissement concernant Dégradé vertical <!-- anchor: warning-about-vertical-flow -->

![Avertissement concernant le dégradé vertical](images/warning-vertical-flow.png "align=center caption=alt")

Dans **Créateur de formes d’onde → Style de l’onde → Dégradé vertical**, le traitement peut prendre beaucoup plus de temps qu’avec les autres options, en particulier avec un dégradé multicolore. Le journal peut se mettre à jour lentement pendant le rendu de l’image. Les grandes images et les traitements par lots importants prennent plus de temps ; laissez donc l’opération se terminer avant de fermer l’application, ou allez boire un café.

## 3. Comprendre l’interface <!-- anchor: interface -->

Audio-SWARM est organisé en espaces de travail dans le panneau de gauche :

-   **Créateur de formes d’onde :** formes d’onde linéaires en barres ou onde sinusoïdale linéaire.
-   **Onde circulaire :** forme d’onde circulaire, spectre radial, forme d’onde circulaire minimaliste ou onde sinusoïdale circulaire.
-   **Format de sortie :** format d’image, transparence, couleur d’arrière-plan uni et options d’image d’arrière-plan.
-   **Association des pochettes :** associe des fichiers image à des fichiers audio dans un dossier.
-   **Affiche vidéo :** associe des fichiers image à des fichiers vidéo dans un dossier.
-   **Aide / À propos / Traduire :** documentation, informations sur l’application et outils de traduction.

La case **Générer uniquement des images** dans la barre latérale indique à Créateur de formes d’onde et Onde circulaire de créer des fichiers image sans intégrer d’illustration dans les fichiers audio.

### Espace de travail Format de sortie <!-- anchor: output-format-workspace -->

-   **Format d’image de sortie :** choisissez PNG, JPG, WEBP, SVG ou PDF. SVG et PDF restent des formats vectoriels redimensionnables.
-   **Transparence :** disponible pour les formats qui la prennent en charge. JPG désactive automatiquement la transparence.
-   **Choisir la couleur de fond :** sélectionne une couleur d’arrière-plan unie. Le contrôle de couleur est verrouillé lorsque la transparence est activée.
-   **Choisir une image d'arrière-plan :** sélectionne une image à placer derrière la forme d’onde. Une image d’arrière-plan peut être utilisée avec tous les formats de sortie. Pour le traitement, la copie de travail de l’image d’arrière-plan est redimensionnée afin que son côté le plus long ne dépasse pas 6 000 pixels ; cela ne réduit pas les dimensions finales de l’illustration.
-   **Remplir (rogner) :** remplit le canevas avec l’image d’arrière-plan en la recadrant si nécessaire.
-   **Mosaïque (motif) :** répète l’image d’arrière-plan sur le canevas.
  Définissez le nombre de colonnes, l’espacement et l’opacité. **Ajuster les lignes exactement (léger étirement, sans marge)** ajuste le motif pour remplir les rangées disponibles sans marges ; lorsque cette option est désactivée, les proportions de l’image sont conservées et des marges peuvent subsister.
-   **Conserver les images à côté des fichiers audio avec illustration intégrée :** activée par défaut. Lorsqu’elle est activée, l’image autonome en pleine résolution est conservée après l’intégration réussie de l’illustration audio. Lorsqu’elle est désactivée, elle est supprimée après une intégration réussie. Si l’intégration échoue, l’image autonome est conservée.

Autres éléments de l’interface :

-   **Champ Chemin d’entrée et Parcourir :** sélectionnent un fichier ou un dossier pour l’espace de travail actif.
-   **Glisser-déposer :** déposez un fichier audio ou un dossier pris en charge sur l’application pour le sélectionner. Dans **Format de sortie**, le dépôt d’une image la sélectionne comme image d’arrière-plan (aucun autre élément ne peut y être déposé).
-   **Sélecteur de langue :** change la langue de l’interface et charge le document Aide correspondant lorsqu’il est disponible. Si le document Aide traduit est absent, Audio-SWARM utilise la version anglaise.
-   **Barre de progression et ligne d’état :** indiquent l’opération en cours et son avancement.
-   **Journal :** consigne les fichiers trouvés, les sorties créées, les avertissements et les erreurs.
-   **Annuler :** demande l’arrêt d’un traitement par lots en cours. Un fichier dont le rendu ou l’encodage a déjà commencé peut devoir terminer cette étape avant que l’annulation prenne effet.

Certains réglages sont partagés. En particulier, les couleurs, la direction du dégradé, le format de sortie, la transparence et les réglages d’arrière-plan s’appliquent à Créateur de formes d’onde et Onde circulaire. La géométrie de forme d’onde sélectionnée dans Créateur de formes d’onde affecte également les modes circulaires en barres. Modifiez les réglages partagés, revenez à l’espace de travail souhaité, puis lancez la génération depuis celui-ci.

Certaines pages sont plus longues que la fenêtre. Utilisez la barre de défilement verticale ou la molette de la souris pour accéder aux commandes situées plus bas.

## 4. Créateur de formes d’onde <!-- anchor: sound-wave-maker -->

![Exemple de forme d’onde avec un dégradé vertical](images/sound-wave-maker.png "align=center caption=alt")

Créateur de formes d’onde crée une image pour chaque fichier audio pris en charge. Ses sous-onglets regroupent les commandes par fonction.

Pour le traitement d’un dossier, les sorties sont placées dans `Waveform_Outputs`, avec une reproduction des sous-dossiers sources. Lorsque **Générer uniquement des images** est activé, les images sont placées dans `Images_only`. Pour un fichier d’entrée unique, la sortie est placée à côté du fichier source.

### Format et résolution <!-- anchor: canvas-resolution -->

-   **Préréglages du canevas :** choisissez une taille de canevas et un rapport hauteur/largeur prédéfinis. La sélection d’un préréglage définit la largeur et la hauteur.
-   **Largeur du canevas / Hauteur du canevas :** définissent les dimensions de l’image, de 10 à 12 000 pixels.
-   **Total Grid Bar Count :** contrôle le nombre de barres, de 20 à 650. Un nombre réduit produit une forme d’onde plus simple et moins dense ; un nombre plus élevé produit une forme d’onde plus dense et peut augmenter le temps de traitement.
-   **Résolution des segments du dégradé :** contrôle le nombre de tranches de couleur utilisées pour le rendu des dégradés, de 5 à 200. Un nombre plus élevé peut produire des transitions plus douces, mais peut augmenter le temps de traitement, en particulier avec Dégradé vertical.
-   **DPI :** définit les métadonnées de résolution d’impression de l’image. Cela ne modifie pas les dimensions en pixels. À dimensions identiques, un DPI plus élevé correspond à une impression physique plus petite.

### Style de l’onde <!-- anchor: waveform-style -->

**Direction du dégradé**

-   **Dégradé vertical** répartit les couleurs du dégradé sur la hauteur de chaque barre.
-   **Dégradé horizontal** répartit les couleurs le long de la forme d’onde, de gauche à droite.

**Géométrie de la forme d’onde**

-   **Barres classiques :** barres rectangulaires aux extrémités plates.
-   **Capsules arrondies :** barres aux extrémités arrondies.
-   **Pics en forme de sucette :** tiges fines avec un embout circulaire à chaque sommet.
-   **Pics pointus :** barres qui se terminent en pointes.
-   **Flèche-lance :** barres avec des extrémités en forme de flèche.

Chaque barre représente l’amplitude du signal audio sur un court intervalle. Sa hauteur reflète le niveau du signal ; le réglage de géométrie détermine la forme de son sommet.

### Sinusoïdal <!-- anchor: sinusoidal -->

La sélection du sous-onglet **Sinusoïdal** remplace les barres classiques par une onde oscillante continue. Les mêmes réglages sont disponibles pour les modes sinusoïdaux linéaire et circulaire ; le mode circulaire ajoute les réglages du rayon de l’anneau.

-   **Cycles d’oscillation :** définit le nombre de cycles complets de l’onde le long de la ligne. La plage disponible va de 1 à 1 000.
-   **Amplitude :** contrôle l’amplitude des oscillations dans la zone de dessin disponible.
-   **Compression :** modifie la répartition des cycles le long de la ligne.
  Les valeurs positives concentrent les cycles vers le centre ; les valeurs négatives les concentrent vers les extrémités ; la valeur zéro conserve une répartition uniforme.
-   **Forme d’onde :** sélectionne **Sinus**, **Triangle**, **Dent de scie** ou **Carrée**.
-   **Arrondi des pics :** modifie la forme des sommets. Pour une onde sinusoïdale, les valeurs faibles rendent la forme plus pointue et les valeurs élevées la rendent plus arrondie. Pour les autres formes d’onde, ce réglage ajuste le caractère harmonique.
-   **Enveloppe :** contrôle la variation de l’amplitude de l’onde sur sa longueur :
    -   **Suivre l’audio :** suit le profil d’amplitude de l’audio.
    -   **Doux :** lisse les variations d’amplitude pilotées par l’audio.
    -   **Marqué :** accentue le contraste entre les parties plus faibles et plus fortes de l’audio.
    -   **Cloche :** applique un profil piloté par l’audio et pondéré vers le centre.
    -   **Extrémités :** applique un profil piloté par l’audio et pondéré vers les extrémités.
    -   **Fondu entrant :** applique un profil piloté par l’audio qui augmente depuis le début.
    -   **Fondu sortant :** applique un profil piloté par l’audio qui diminue vers la fin.
    -   **Plate :** produit une amplitude constante et n’utilise pas le signal audio. Cela crée une onde uniforme et nette, utile pour vérifier les autres réglages sinusoïdaux.
-   **Épaisseur du trait :** contrôle l’épaisseur du trait rendu.

Le mode Sinusoïdal linéaire utilise les dimensions du canevas, les couleurs, les réglages de dégradé et les options Format de sortie de Créateur de formes d’onde. Lorsque le sous-onglet Sinusoïdal est actif, l’onde sinusoïdale remplace les barres classiques.

### Couleurs <!-- anchor: colors -->

Le sous-onglet Couleurs permet de créer un dégradé ou d’utiliser une seule couleur unie.

-   **Couleurs :** chaque bouton Couleur représente un point de couleur. Cliquez dessus pour ouvrir le sélecteur de couleurs. La barre d’aperçu montre le mélange des couleurs sélectionnées.
-   **Ajouter une couleur :** ajoute un point de couleur supplémentaire. Jusqu’à 24 points sont pris en charge.
-   **Supprimer la dernière couleur :** supprime le dernier point de couleur. Le mode dégradé conserve au moins deux points.
-   **Inverser le sens du dégradé :** inverse l’ordre des couleurs du dégradé.
-   **Couleur unie :** utilise une seule couleur sélectionnée pour toute la forme d’onde, sans découpage du dégradé. Le traitement est plus rapide, en particulier avec Dégradé vertical. Inverser le sens du dégradé et le traitement par tranches du dégradé sont désactivés dans ce mode.

### Format de sortie <!-- anchor: output-format -->

Utilisez l’espace de travail séparé **Format de sortie** pour choisir PNG, JPG, WEBP, SVG ou PDF, configurer la transparence et sélectionner une couleur d’arrière-plan unie ou une image d’arrière-plan. Consultez la description de Format de sortie dans la section consacrée à l’interface ainsi que les réglages partagés décrits dans la section Onde circulaire.

## 5. Onde circulaire <!-- anchor: circular-waveform -->

![Onde circulaire vers l’extérieur --- géométrie Capsules arrondies](images/circular-waveform.png "align=center caption=alt")

Onde circulaire crée des visualisations circulaires à partir de fichiers audio. Sélectionnez l’un des modes disponibles.

### Réglages communs <!-- anchor: shared-settings -->

-   **Taille de sortie :** définit les dimensions de l’image carrée, de 256 à 12 000 pixels par côté.
-   **Rotation :** fait pivoter l’illustration générée de 0° à 359°.

### Mode : Onde circulaire <!-- anchor: mode-circular-waveform -->

Affiche des barres de forme d’onde disposées autour d’un cercle.

-   **Rayon intérieur :** contrôle la taille de l’espace vide au centre.
-   **Vers l’extérieur / Vers l’intérieur :** détermine si les barres s’étendent à partir de la ligne de base circulaire vers l’extérieur, vers le centre ou dans les deux directions. Au moins une direction reste sélectionnée.
-   **Géométrie de la forme d’onde :** utilise la géométrie sélectionnée dans Créateur de formes d’onde → Style de l’onde.

### Mode : Spectre radial <!-- anchor: mode-radial-spectrum -->

Affiche l’énergie des fréquences audio sous forme de barres radiales disposées autour d’un cercle.

-   **Rayon intérieur :** contrôle la taille de l’ouverture centrale.
-   **Bandes de fréquence :** définit le nombre de bandes de fréquence représentées autour du cercle.
-   **Sensibilité :** contrôle l’intensité visuelle des barres du spectre.
-   **Vers l’extérieur / Vers l’intérieur :** détermine la direction dans laquelle les barres s’étendent.

### Mode : Onde circulaire minimaliste <!-- anchor: mode-minimal-circular-waveform -->

Trace une ligne continue autour d’un cercle plutôt que des barres individuelles.

-   **Rayon de base :** contrôle le rayon de base de la ligne circulaire.
-   **Amplitude de l’onde :** contrôle l’écart de la ligne par rapport à son rayon de base.
-   **Épaisseur du trait :** contrôle l’épaisseur du trait.

Ce mode n’utilise ni le sélecteur de géométrie des formes d’onde ni les commandes de direction Vers l’intérieur/Vers l’extérieur.

### Mode : Onde sinusoïdale <!-- anchor: mode-sinusoidal-wave -->

Trace une onde sinusoïdale continue autour d’un anneau. Il utilise les mêmes commandes **Cycles d’oscillation**, **Amplitude**, **Compression**, **Forme d’onde**, **Arrondi des pics**, **Enveloppe** et **Épaisseur du trait** que celles décrites dans la section Créateur de formes d’onde → Sinusoïdal.

-   **Rayon intérieur :** définit la limite intérieure de l’anneau.
-   **Rayon extérieur :** définit la limite extérieure de l’anneau.

L’onde sinusoïdale utilise la taille du canevas circulaire, la rotation, les couleurs, les réglages de dégradé et les options Format de sortie.

### Couleurs et réglages de sortie partagés <!-- anchor: shared-colors-and-output-settings -->

Onde circulaire partage avec Créateur de formes d’onde les points de couleur, la direction du dégradé, le format de sortie, la transparence, les réglages d’arrière-plan, le DPI et la préférence d’intégration des illustrations. Les réglages Dégradé vertical et Dégradé horizontal dans Créateur de formes d’onde → Style de l’onde affectent également l’application des couleurs du dégradé aux illustrations circulaires.

Pour le traitement d’un dossier, les sorties sont placées dans `Circular_Waveform_Outputs`, avec une reproduction des sous-dossiers sources. Lorsque **Générer uniquement des images** est activé, les images sont placées dans `Images_only`. Les différents modes circulaires utilisent des suffixes de nom de fichier distincts.

## 6. Association des pochettes <!-- anchor: bulk-artwork-linker -->

Association des pochettes associe les fichiers audio pris en charge (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) aux images **PNG, JPG ou JPEG** du dossier sélectionné.

Il trie séparément les listes de noms de fichiers audio et d’images, puis associe les fichiers selon leur position dans ces listes. Renommez les fichiers afin que l’ordre alphabétique corresponde aux associations souhaitées avant de commencer. L’outil analyse uniquement le niveau supérieur du dossier sélectionné, et non ses sous-dossiers. Si le nombre de fichiers audio et d’images diffère, il traite uniquement les paires complètes disponibles et consigne un avertissement.

### Redimensionnement des images <!-- anchor: image-resizing -->

Le redimensionneur facultatif peut utiliser un préréglage ou des dimensions personnalisées comprises entre 10 et 12 000 pixels en largeur et en hauteur. Lorsque la conservation du rapport hauteur/largeur est activée, l’image est ajustée à l’intérieur du canevas cible et des marges peuvent être ajoutées. Lorsque la conservation du rapport hauteur/largeur est désactivée, l’image est étirée aux dimensions exactes de la cible. Le redimensionnement nécessite Pillow ; si Pillow n’est pas disponible, l’image d’origine est utilisée.

### Sortie audio <!-- anchor: audio-output -->

Lorsque l’intégration est prise en charge, les sorties MP3, OGG/OGA, FLAC, M4A et AIFF/AIF sont enregistrées dans de nouveaux fichiers dont le nom contient `_with_art`. Les fichiers AAC bruts sont placés dans un conteneur M4A avec leur flux audio AAC inchangé. Dans ce processus, WAV ne stocke pas de pochette intégrée ; le fichier audio et l’image sont donc enregistrés côte à côte. L’intégration des illustrations OGG/OGA et AIFF/AIF nécessite Mutagen.

**Audio-SWARM ne réencode, ne retraite, ne transforme et ne modifie jamais le flux audio d’origine.** La sortie audio est une copie directe des données audio d’origine, à laquelle l’illustration est ajoutée séparément lorsque l’intégration est prise en charge. Comme aucun réencodage n’a lieu, l’audio ne subit aucune perte de qualité liée au réencodage.

Les résultats sont placés dans `Merged_Tracks_Outputs`.

## 7. Affiche vidéo <!-- anchor: video-poster -->

Affiche vidéo associe des fichiers vidéo à des images d’illustration correspondantes et ajoute l’image à la vidéo comme illustration d’affiche.

Les conteneurs vidéo pris en charge sont **MP4, M4V, MOV et MKV**. Les images associées prises en charge sont PNG, JPG et JPEG. L’outil associe les listes de noms de fichiers vidéo et d’images, triées séparément, selon leur position ; renommez les fichiers si nécessaire pour que l’ordre alphabétique corresponde aux associations souhaitées. Il traite uniquement le niveau supérieur du dossier sélectionné et ne recherche pas dans les sous-dossiers. Si les deux listes contiennent un nombre différent de fichiers, seules les paires complètes disponibles sont traitées et un avertissement est consigné.

### Redimensionnement des images <!-- anchor: image-resizing-1 -->

Le redimensionneur facultatif utilise les mêmes commandes de préréglage et de dimensions personnalisées que Association des pochettes. La largeur et la hauteur peuvent être définies entre 10 et 12 000 pixels. Lorsque la conservation du rapport hauteur/largeur est activée, l’image est ajustée à l’intérieur du canevas cible ; sinon, elle est étirée aux dimensions exactes.

### Sortie vidéo <!-- anchor: video-output -->

Les résultats sont placés dans `Video_Poster_Outputs`. Les flux vidéo et audio sont copiés sans réencodage ; l’image d’affiche est ajoutée au conteneur de sortie.

## 8. Traitement par lots et dossiers de sortie <!-- anchor: batch-output -->

Créateur de formes d’onde et Onde circulaire traitent les dossiers récursivement. Leurs dossiers de sortie conservent l’arborescence des sous-dossiers sources, afin que des fichiers portant le même nom dans différents dossiers sources n’entrent pas en collision. Association des pochettes et Affiche vidéo traitent uniquement le niveau supérieur du dossier sélectionné.

-   Créateur de formes d’onde : `Waveform_Outputs`
-   Onde circulaire : `Circular_Waveform_Outputs`
-   Association des pochettes : `Merged_Tracks_Outputs`
-   Affiche vidéo : `Video_Poster_Outputs`
-   Générer uniquement des images : `Images_only`

Pour un fichier audio unique dans Créateur de formes d’onde ou Onde circulaire, la sortie est placée à côté du fichier source. Avant un traitement par lots important, vérifiez le dossier sélectionné et l’emplacement de sortie. Relancer le même traitement peut remplacer une sortie existante portant le même nom. Conservez des sauvegardes des fichiers importants et évitez de placer des fichiers d’entrée sans rapport avec le traitement dans les dossiers de sortie générés.

## 9. Résolution et performances <!-- anchor: resolution-performance -->

La largeur et la hauteur du canevas définissent les dimensions de l’image en pixels. Créateur de formes d’onde et les outils de redimensionnement des images acceptent des dimensions comprises entre 10 et 12 000 pixels. Les illustrations circulaires utilisent un canevas carré de 256 à 12 000 pixels par côté. Le DPI contrôle les métadonnées de résolution d’impression et ne modifie pas les dimensions en pixels.

Les images plus grandes nécessitent davantage de mémoire et de temps de traitement et produisent des fichiers plus volumineux. Un nombre de barres plus élevé produit davantage de barres et peut rendre chacune d’elles plus étroite. La résolution des tranches de dégradé contrôle le nombre d’étapes de couleur discrètes utilisées par les styles de dégradé découpés ; un plus grand nombre de tranches peut produire des transitions plus douces, mais le traitement peut être plus long.

Couleur unie évite le traitement par tranches du dégradé. Pour un premier essai, utilisez une taille d’image modérée et un petit nombre de fichiers d’entrée avant de lancer le rendu d’un lot très important.

## 10. Référence des couleurs et des géométries <!-- anchor: colors-geometry -->

-   **Barres classiques / Rectangle :** barres classiques aux extrémités plates.
-   **Capsules arrondies :** barres aux extrémités arrondies.
-   **Pics en forme de sucette :** tige fine avec un embout circulaire au sommet.
-   **Pics pointus :** barres qui se terminent par des pointes triangulaires.
-   **Flèche-lance :** tiges avec une extrémité nettement en forme de flèche.

Utilisez **Dégradé vertical** lorsque vous souhaitez que la couleur varie sur la hauteur de chaque barre. Utilisez **Dégradé horizontal** lorsque le dégradé doit aller d’un côté à l’autre de la forme d’onde. **Couleur unie** utilise une seule couleur et évite le traitement par tranches du dégradé. Les points de couleur définissent les étapes du dégradé ; l’aperçu en montre l’ordre.

## 11. Interface en ligne de commande <!-- anchor: command-line -->

Audio-SWARM comprend une interface en ligne de commande qui utilise le même moteur de traitement que l’application de bureau. Elle n’ouvre pas l’interface graphique.

Exécutez les commandes depuis le répertoire du projet Audio-SWARM :

`python3 -m app.cli --help`

Commandes disponibles :

-   `waveform` génère des images de formes d’onde classiques à partir d’un fichier audio ou d’un dossier.
-   `circular` génère des visualisations circulaires de formes d’onde, de spectre radial ou de formes d’onde minimalistes.
-   `sinusoidal` génère une onde sinusoïdale linéaire ou circulaire.
-   `artwork` intègre des illustrations aux pistes audio d’un dossier.
-   `languages` répertorie les codes de langue disponibles dans l’interface en ligne de commande.

Exemples :
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```

Utilisez `--lang` pour sélectionner la langue des messages de l’interface en ligne de commande et `--quiet` pour supprimer les messages de progression habituels. Pour afficher toutes les options d’une commande, ajoutez `--help`, par exemple :

`python3 -m app.cli sinusoidal --help`

## 12. Dépannage <!-- anchor: troubleshooting -->

-   **Aucun fichier trouvé :** vérifiez que le chemin est correct et qu’il contient un type de fichier pris en charge par l’espace de travail sélectionné.
-   **Illustration manquante ou association incomplète :** Association des pochettes et Affiche vidéo associent des listes triées séparément selon leur position. Vérifiez les noms de fichiers et le nombre de fichiers dans chaque liste.
-   **Emplacement de sortie inattendu :** vérifiez le message de fin et le nom du dossier de sortie de l’espace de travail.
-   **Un fichier a été remplacé :** les noms de sortie peuvent correspondre à ceux d’exécutions précédentes. Sauvegardez les résultats ou déplacez-les avant de relancer le traitement.
-   **Échec de l’intégration :** consultez le journal de l’application et vérifiez que FFmpeg est installé et peut lire le fichier source. Certains formats audio nécessitent également Mutagen.
-   **Rendu lent ou forte consommation de mémoire :** réduisez les dimensions en pixels, la taille du lot ou le nombre de barres et de tranches de dégradé.
-   **Fichier d’aide manquant dans une langue :** Audio-SWARM utilise `help/en.md` si le fichier d’aide de la langue sélectionnée n’est pas disponible.

Si le problème persiste, conservez le texte du journal et indiquez l’espace de travail, le mode, le format du fichier et les réglages sélectionnés lorsque vous signalez le problème.

## 13. Langues et contributions <!-- anchor: languages-contributions -->

Les traductions de l’interface sont stockées sous forme de fichiers JSON dans `languages/`. Les documents d’aide sont des fichiers Markdown dans `help/`, et les documents À propos sont des fichiers Markdown dans `about/`. Les fichiers JSON et Markdown utilisent le code de langue comme nom de fichier, par exemple `en.md` pour l’anglais, `fr.md` pour le français ou `ja.md` pour le japonais.

Pour contribuer à une traduction, vous pouvez le faire directement dans l’interface d’Audio-SWARM, dans Aide / À propos / Traduire → onglet Traduction.

## 14. Outil de traduction d’Audio-SWARM <!-- anchor: translation-tool -->

#### [Envoyer votre traduction sur GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

L’outil Traduction permet de traduire Audio-SWARM dans une autre langue ou de corriger une traduction existante directement depuis l’application. Il permet également de vérifier immédiatement si le texte traduit d’un élément est trop long. Vous n’avez pas besoin de modifier les fichiers JSON manuellement.

![L’outil de traduction dans Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Créer une traduction <!-- anchor: creating-a-translation -->

Cliquez sur **Nouvelle traduction** pour créer un projet de traduction.

Une boîte de dialogue apparaît avec deux sélecteurs de langue :

![Créer une nouvelle traduction](images/new-translation.jpg "align=center caption=alt")

-   **Traduire depuis :** la langue d’origine à partir de laquelle vous souhaitez traduire. L’anglais est recommandé, mais vous pouvez sélectionner une autre langue. Cette liste contient uniquement les langues pour lesquelles une traduction existe déjà dans Audio-SWARM.
-   **Traduire vers :** la langue vers laquelle vous souhaitez traduire. La liste contient 172 langues disponibles dans le dictionnaire de langues. J’ai utilisé ISO 639-1 (codes de langue à deux lettres) pour la liste des langues d’Audio-SWARM. Une exception : `tw` n’est pas un code de langue ISO 639-1 officiel. Je l’ai utilisé comme code personnalisé pour le chinois traditionnel, plutôt que `zh-TW` ou `zh-Hant`. Par souci de simplicité, j’ai conservé le système de codes à deux lettres pour la liste et reporté les codes à trois lettres tels que `pcm`.

Après avoir sélectionné les deux langues, cliquez sur **Accepter** pour créer la traduction.

Audio-SWARM crée un nouveau fichier de langue à partir d’une copie de la langue source sélectionnée. La nouvelle traduction contient donc initialement le texte d’origine, y compris les caractères spéciaux, les emojis, les sauts de ligne et les variables telles que `{filename}` ou `{value}`. Rien n’est automatiquement supprimé ou remplacé.

La nouvelle langue est ensuite ajoutée à vos projets de traduction.

### Interface de traduction <!-- anchor: translation-interface -->

L’éditeur affiche deux colonnes :

-   **Colonne de gauche --- Source :** affiche le texte d’origine de la langue sélectionnée dans le champ **Traduire depuis**. Cette colonne sert de référence et ne peut pas être modifiée. Vous pouvez sélectionner des mots ou des phrases et utiliser %% Ctrl %% + %% C %% pour copier du texte si vous avez effacé par erreur, dans l’autre colonne, un élément qui n’aurait pas dû être supprimé. C’est toutefois la seule action possible dans cette colonne.
-   **Colonne de droite --- Traduction :** contient le texte du fichier de langue cible. C’est ici que vous rédigez ou corrigez vos traductions.

Chaque entrée correspond à la même entrée dans la langue source. Les sections sont séparées pour faciliter la navigation.

Cliquez sur une entrée de traduction pour la modifier. Vous pouvez sélectionner, copier et coller du texte entre les deux colonnes si nécessaire.

### Important ! <!-- anchor: important -->

-   **Conservez les éléments spéciaux tels que les `{variables}`, `\n`, la ponctuation et les autres marqueurs de formatage lorsqu’ils sont requis par le texte d’origine.** Ces éléments peuvent être utilisés par Audio-SWARM et ne doivent pas être supprimés accidentellement.

#### Vous pouvez laisser des entrées sans traduction et y revenir plus tard en cliquant sur le bouton « Enregistrer la traduction ».

### Projets de traduction <!-- anchor: translation-projects -->

La liste des projets contient les langues que vous avez créées ou sur lesquelles vous travaillez actuellement.

![Projets de traduction](images/translation-project.jpg "align=center caption=alt")

Si vous travaillez sur plusieurs traductions, sélectionnez dans la liste des projets la langue que vous souhaitez modifier. Vous pouvez passer d’un projet à l’autre sans créer une nouvelle traduction à chaque fois.

Vos traductions sont enregistrées dans leurs fichiers de langue respectifs ; chaque projet reste donc indépendant.

### Les trois boutons du bas <!-- anchor: the-three-buttons-at-the-bottom -->

**Nouvelle traduction**

Crée un nouveau projet de traduction. Choisissez la langue source dans **Traduire depuis :** et la langue de destination dans **Traduire vers :**. Le fichier de langue de destination est créé à partir du fichier source et enregistré comme projet de traduction.

**Enregistrer la traduction**

Enregistre votre traduction actuelle dans son fichier de langue. Vous pouvez enregistrer votre travail à tout moment, même si la traduction est incomplète.

Il est recommandé d’enregistrer régulièrement votre travail pendant la traduction.

**Recharger l’interface**

Recharge l’interface Audio-SWARM en utilisant la langue du projet de traduction **actuellement sélectionné**.

Ce bouton est particulièrement utile pendant la traduction, car il permet de voir le résultat dans l’application elle-même, plutôt que de se fier uniquement au texte affiché dans l’éditeur.

Par exemple, vous pouvez :

1.  Traduire plusieurs entrées.
2.  Cliquer sur **Enregistrer la traduction**.
3.  Cliquer sur **Recharger l’interface**.
4.  Audio-SWARM bascule son interface dans la langue que vous traduisez.
5.  Vérifier les menus, boutons, onglets, libellés et autres éléments de l’interface pour voir le rendu de vos traductions dans leur contexte réel.

Il s’agit d’un aperçu en direct de votre traduction dans Audio-SWARM. Il peut vous aider à repérer les formulations trop longues, peu claires, incorrectes ou inadaptées à l’interface.

**Important :** Recharger l’interface modifie la langue actuellement affichée par Audio-SWARM. Si votre traduction est incomplète, certaines entrées non traduites peuvent encore apparaître dans la langue d’origine. C’est normal et cela vous permet de continuer à utiliser l’application pendant la traduction. **Ne supprimez aucune entrée avant d’avoir cliqué sur « Enregistrer la traduction » !** Si vous le faites, certaines parties de l’interface n’auront plus de texte lorsque vous cliquerez sur « Recharger l’interface » dans la langue que vous traduisez.

Vous pouvez revenir à une autre langue à l’aide du mécanisme de sélection/rechargement de langue situé près de **Thème**.

### Conseils aux traducteurs <!-- anchor: tips-for-translators -->

-   Vous n’avez pas besoin de tout traduire en une seule session.
-   Enregistrez régulièrement votre travail.
-   Utilisez Recharger l’interface pour vérifier vos traductions dans leur contexte.
-   Préférez des formulations claires, naturelles et concises, adaptées aux interfaces logicielles.
-   Évitez les traductions inutilement longues pour les boutons, les onglets et les libellés.
-   Ne modifiez pas les variables, les marqueurs de formatage ou les caractères spéciaux, sauf si vous savez qu’ils doivent l’être.
-   Si une traduction semble étrange dans l’application, revenez à l’éditeur, corrigez-la, enregistrez-la et rechargez l’interface.

## [Envoyer votre traduction](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

Si vous souhaitez contribuer à Audio-SWARM, vous pouvez m’envoyer votre fichier de langue traduit.

1.  **Localisez votre fichier de traduction.** Ouvrez le dossier d’installation d’Audio-SWARM et trouvez le dossier **`languages`** (visible à côté de `main.py` et du lanceur Audio-SWARM). Ouvrez-le et repérez le fichier portant le **code à deux lettres de la langue que vous avez traduite** (par exemple `fr` pour le français, `de` pour l’allemand ou `ja` pour le japonais). Selon les paramètres de votre système d’exploitation, l’extension `.json` peut ne pas être visible.
2.  Consultez la [**page GitHub Discussions d’Audio-SWARM**](https://github.com/PatLabGit/Audio-SWARM/discussions/1). 
3.  Ouvrez la discussion consacrée à l’envoi des traductions et joignez votre fichier à votre commentaire.

Vous n’avez pas besoin de modifier le code source ni d’envoyer une pull request.

Vous pouvez utiliser un compte GitHub sous pseudonyme si vous préférez ne pas révéler votre véritable identité.

Toutes les contributions sont les bienvenues. Merci de contribuer à rendre Audio-SWARM accessible à davantage de personnes !

Merci de contribuer à rendre Audio-SWARM accessible à davantage de personnes.

## Traduire le fichier Aide <!-- anchor: translate-the-help-file -->

**Copiez le fichier anglais depuis le dossier `help`**, traduisez son texte et ses titres, puis enregistrez-le en utilisant le code de langue approprié. Conservez les commentaires d’ancrage HTML du fichier Aide et les cibles du sommaire afin que les liens des sections continuent de fonctionner. Enregistrez le fichier en UTF-8 !

Ne traduisez pas les noms de fichiers, les exemples de code, les identifiants de réglages ou les noms de dossiers lorsqu’ils doivent correspondre à ceux de l’application. Gardez la traduction alignée sur le document maître anglais et signalez les formulations peu claires ou les comportements qui semblent obsolètes. Si un fichier Aide ou À propos propre à une langue est absent, Audio-SWARM utilise le document anglais correspondant.

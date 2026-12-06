# Audio-SWARM Help

-   [Table Of Contents](#contents)

**Audio-SWARM**: Audio-Sound Waveform & bulk Album/Artwork-cover batch Remix Motif.

Audio-SWARM creates waveform artwork and other audio visualizations, processes artwork in batches, and can attach artwork to supported audio and video files.

-   **Sound Wave Maker** creates conventional bar waveforms or linear sinusoidal waves.
-   **Circular Waveform** creates circular bar waveforms, radial spectra, minimal circular line designs, and circular sinusoidal waves.
-   **Bulk Artwork Linker** pairs existing images with audio files and embeds artwork where supported.
-   **Video Poster** pairs images with video files and attaches poster artwork to supported video containers.

The **Output Format** workspace controls image formats, transparency, solid-color backdrops, and image backdrops. Audio-SWARM can export raster images and scalable vector artwork. The **Generate Image Only** option skips audio artwork embedding and creates image files only.

Generated artwork can be used for album covers, framed waveform artwork, wall art, and large-format printing. Maximum dimensions depend on the workspace and mode: Sound Wave Maker and the artwork resizers allow dimensions up to 12,000 pixels; circular artwork supports up to 12,000 × 12,000 pixels.

## Contents <!-- anchor: contents -->

- [1. What is Audio-SWARM?](#what-is-swarm)
  ├── [Image output](#image-output)
  └── [Embedding artwork and preserving audio](#embedding-artwork-and-preserving-audio)
- [2. Quick start](#quick-start)
  ├── [About sliders](#about-sliders)
  └── [Warning about Vertical Flow](#warning-about-vertical-flow)
- [3. Understanding the interface](#interface)
  └── [Output Format workspace](#output-format-workspace)
- [4. Sound Wave Maker](#sound-wave-maker)
  ├── [Canvas & Resolution](#canvas-resolution)
  ├── [Waveform Style](#waveform-style)
  ├── [Sinusoidal](#sinusoidal)
  ├── [Colors](#colors)
  └── [Output Format](#output-format)
- [5. Circular Waveform](#circular-waveform)
  ├── [Shared settings](#shared-settings)
  ├── [Mode: Circular Waveform](#mode-circular-waveform)
  ├── [Mode: Radial Spectrum](#mode-radial-spectrum)
  ├── [Mode: Minimal Circular Waveform](#mode-minimal-circular-waveform)
  ├── [Mode: Sinusoidal Wave](#mode-sinusoidal-wave)
  └── [Shared colors and output settings](#shared-colors-and-output-settings)
- [6. Bulk Artwork Linker](#bulk-artwork-linker)
  ├── [Image resizing](#image-resizing)
  └── [Audio output](#audio-output)
- [7. Video Poster](#video-poster)
  ├── [Image resizing](#image-resizing-1)
  └── [Video output](#video-output)
- [8. Batch processing and output folders](#batch-output)
- [9. Resolution and performance](#resolution-performance)
- [10. Colors and geometry reference](#colors-geometry)
- [11. Command-line interface](#command-line)
- [12. Troubleshooting](#troubleshooting)
- [13. Languages and contributions](#languages-contributions)
- [14. Audio-SWARM's translation tool](#translation-tool)
  ├── [Creating a translation](#creating-a-translation)
  ├── [Translation interface](#translation-interface)
  ├── [Important!](#important)
  ├── [Translation projects](#translation-projects)
  ├── [The three buttons at the bottom](#the-three-buttons-at-the-bottom)
  └── [Tips for translators](#tips-for-translators)
- [15. Submit your translation](#submit-translation)
- [Translate the Help file](#translate-the-help-file)

## 1. What is Audio-SWARM? <!-- anchor: what-is-swarm -->

**Audio-SWARM** creates visual artwork from audio files and can add cover images to supported audio and video formats. Its main workspaces are:

-   **Sound Wave Maker** creates conventional waveform bars or a sinusoidal wave. It provides vertical or horizontal color flow, bar geometry, colors, gradients, and resolution settings.
-   **Circular Waveform** creates circular waveform bars, radial spectrum visualizations, minimal circular line designs, and sinusoidal waves arranged around a ring.
-   **Output Format** controls image format, transparency, solid-color backgrounds, and backdrop images for waveform artwork.
-   **Bulk Artwork Linker** pairs existing images with audio files in the selected folder and embeds cover artwork when the audio format supports it. Files are paired by sorted filename order.
-   **Video Poster** pairs images with video files and attaches the image as poster artwork when the video container supports it.
-   **Help / About / Translate** contains the documentation, application information, and translation tool (yes I did put a translation tool 😁 ).

### Image output <!-- anchor: image-output -->

Sound Wave Maker and Circular Waveform support **PNG, JPG, WEBP, SVG, and PDF**. SVG and PDF are vector formats and remain scalable. PNG supports transparency. JPG does not support transparency; selecting JPG automatically disables the transparency option. WEBP, SVG, and PDF are not embedded directly as audio cover art. When audio artwork embedding is requested with one of those formats, Audio-SWARM uses a PNG copy for the embedded cover while retaining the selected format for the standalone image.

### Embedding artwork and preserving audio <!-- anchor: embedding-artwork-and-preserving-audio -->

When supported, Audio-SWARM embeds artwork in a new output copy of **MP3, OGG/OGA, FLAC, M4A, and AIFF/AIF** audio files. OGG/OGA and AIFF/AIF artwork embedding require the optional Python package `mutagen`. WAV does not embed cover artwork in this workflow, so the audio file and image are saved side by side.

**Raw AAC is handled separately:** Audio-SWARM places the original AAC audio stream inside an M4A container and creates a file ending in `_with_art.m4a`. The audio stream itself is not re-encoded or resampled.

Audio-SWARM does not modify the source audio file. When it creates an output audio file with embedded artwork, it copies the original encoded audio stream without re-encoding or resampling it. A temporary analysis copy may be used to calculate the waveform; it is deleted afterward and is not used as the saved audio output.

## 2. Quick start <!-- anchor: quick-start -->

1.  **Choose your input.** In **Sound Wave Maker** or **Circular Waveform**, select one supported audio file or a folder for batch processing. Use Browse or drag and drop a supported file or folder onto the Audio-SWARM window.
    -   **Bulk Artwork Linker** needs a folder containing audio files  and artwork images.
    -   **Video Poster** needs a folder containing video files and  companion poster images.
2.  **Select the workspace** for the task: Sound Wave Maker, Circular Waveform, Output Format, Bulk Artwork Linker, or Video Poster.
3.  Adjust the settings. If you are unsure where to start, use the defaults. Sound Wave Maker and Circular Waveform default to PNG output. Use **Output Format** to choose another format or configure a backdrop.
4.  Press the generation or processing button. Watch the status, progress bar, and log at the bottom. Dropping a file or folder only selects the input; it does not start processing.
5.  When processing finishes, check the output folder named in the log or completion message.

Sound Wave Maker and Circular Waveform process folders recursively and preserve the source subfolder structure in their output. Bulk Artwork Linker and Video Poster pair files in the selected folder using separately sorted filename lists. They do not guess which image belongs to which file, so make sure the alphabetical order produces the intended pairs.

### About sliders <!-- anchor: about-sliders -->

![Sliders can be very precise if you click beside the slider handle](images/beside-cursor.png "align=center caption=alt")

Choose the desired value, then fine-tune it by clicking beside the slider handle.

### Warning about Vertical Flow <!-- anchor: warning-about-vertical-flow -->

![Warning Vertical Flow](images/warning-vertical-flow.png "align=center caption=alt")

In **Sound Wave Maker → Waveform Style → Vertical Flow**, processing can take much longer than with other options, especially when using a multicolored gradient. The log may update slowly while the image is being rendered. Large images and large batches take longer, so allow the operation to finish before closing the application, or go to drink a coffee.

## 3. Understanding the interface <!-- anchor: interface -->

Audio-SWARM is organized into workspaces in the left panel:

-   **Sound Wave Maker:** linear waveform bars or a linear sinusoidal wave.
-   **Circular Waveform:** circular waveform, radial spectrum, minimal circular waveform, or circular sinusoidal wave.
-   **Output Format:** image format, transparency, solid backdrop color, and backdrop image options.
-   **Bulk Artwork Linker:** pairs image files with audio files in a folder.
-   **Video Poster:** pairs image files with video files in a folder.
-   **Help / About / Translate:** documentation, application information, and translation tools.

The **Generate Image Only** checkbox in the sidebar tells Sound Wave Maker and Circular Waveform to create image files without embedding artwork in audio files.

### Output Format workspace <!-- anchor: output-format-workspace -->

-   **Output Image Format:** choose PNG, JPG, WEBP, SVG, or PDF. SVG and PDF remain scalable vector formats.
-   **Transparency:** available for formats that support it. JPG automatically disables transparency.
-   **Pick Backdrop Color:** selects a solid background color. The color control is locked while transparency is enabled.
-   **Pick Backdrop Image:** selects an image to use behind the waveform. A backdrop image can be used with every output format. For processing, the backdrop image's working copy is scaled so its longest side does not exceed 6,000 pixels; this does not reduce the final artwork's output dimensions.
-   **Fill (crop):** fills the canvas with the backdrop image, cropping it as needed.
-   **Tile (pattern):** repeats the backdrop image across the canvas.
 Set the number of columns, spacing, and opacity. **Fit rows exactly** adjusts the pattern to fill the available rows without margins; when it is off, the image proportions are retained and margins may remain.
-   **Keep images alongside embedded audio:** enabled by default. When enabled, the standalone full-resolution image is kept after successful audio artwork embedding. When disabled, it is removed after successful embedding. If embedding fails, the standalone image is retained.

Other interface elements:

-   **Input path field and Browse:** select a file or folder for the active workspace.
-   **Drag and drop:** drop a supported audio file or folder onto the application to select it. On **Output Format,** dropping an image selects it as the backdrop image (nothing else can be dropped).
-   **Language selector:** changes the interface language and loads the matching Help document when available. If a translated Help document is missing, Audio-SWARM falls back to English.
-   **Progress bar and status line:** show the current operation and its progress.
-   **Log:** records files found, outputs created, warnings, and errors.
-   **Cancel:** asks an active batch to stop. A file already being rendered or encoded may need to finish its current step before cancellation takes effect.

Some settings are shared. In particular, colors, gradient direction, output format, transparency, and backdrop settings apply to Sound Wave Maker and Circular Waveform. Waveform geometry selected in Sound Wave Maker also affects circular bar modes. Change shared settings, return to the workspace you want to render, and start generation there.

Some pages are taller than the window. Use the vertical scrollbar or mouse wheel to reach controls farther down the page.

## 4. Sound Wave Maker <!-- anchor: sound-wave-maker -->

![Example of a waveform with a vertical gradient](images/sound-wave-maker.png "align=center caption=alt")

Sound Wave Maker creates an image from each supported audio file. Its sub-tabs group the controls by purpose.

For folder processing, outputs are placed in `Waveform_Outputs`, with source subfolders mirrored below it. With **Generate Image Only** enabled, images are placed in `Images_only`. For a single input file, the output is placed beside the source file.

### Canvas & Resolution <!-- anchor: canvas-resolution -->

-   **Canvas Presets:** choose a predefined canvas size and aspect ratio. Selecting a preset sets the width and height.
-   **Canvas Width Limit / Canvas Height Limit:** set the image dimensions from 10 to 12,000 pixels.
-   **Total Grid Bar Count:** controls the number of bars, from 20 to 650. Fewer bars create a simpler, less dense waveform; more bars create a denser waveform and can increase processing time.
-   **Gradient Processing Slice Resolution:** controls the number of color slices used to render gradients, from 5 to 200. More slices can produce smoother transitions but may increase processing time, especially with Vertical Flow.
-   **DPI:** sets the image's print-resolution metadata. It does not change the pixel dimensions. At the same pixel dimensions, a higher DPI corresponds to a smaller physical print.

### Waveform Style <!-- anchor: waveform-style -->

**Gradient direction**

-   **Vertical Flow** maps gradient colors along the height of each bar.
-   **Horizontal Flow** maps colors along the waveform from left to right.

**Waveform geometry**

-   **Standard Classic Bars:** rectangular bars with flat ends.
-   **Smooth Capsules:** bars with rounded ends.
-   **Lollipop:** narrow stems with a circular cap at each peak.
-   **Sharp Spikes:** bars that taper to pointed peaks.
-   **Arrow-Spear:** bars with arrow-shaped heads.

Each bar represents the audio signal's amplitude over a short interval.
Its height reflects the signal level; the geometry setting changes how the bar's peak is drawn.

### Sinusoidal <!-- anchor: sinusoidal -->

Selecting the **Sinusoidal** sub-tab replaces the conventional bars with a continuous oscillating wave. The same settings are available for linear and circular sinusoidal modes, with ring-radius controls added for the circular mode.

-   **Oscillation Cycles:** sets the number of complete wave cycles along the line. The available range is 1 to 1,000.
-   **Amplitude:** controls the size of the oscillations within the available drawing area.
-   **Compression:** changes how cycles are distributed along the line.
 Positive values concentrate cycles toward the centre; negative values concentrate them toward the ends; zero keeps their distribution even.
-   **Wave Shape:** selects **Sine**, **Triangle**, **Sawtooth**, or **Square**.
-   **Peak Roundness:** changes the character of the peaks. For a sine wave, lower values make the shape more pointed and higher values make it rounder. For other wave shapes, it adjusts the harmonic character.
-   **Envelope:** controls how the wave's amplitude varies along its length:
    -   **Follow audio:** follows the audio's amplitude profile.
    -   **Soft:** smooths the audio-driven amplitude changes.
    -   **Sharp:** increases contrast between quieter and louder parts of the audio.
    -   **Bell:** applies an audio-driven profile weighted toward the centre.
    -   **Edges:** applies an audio-driven profile weighted toward the ends.
    -   **Fade in:** applies an audio-driven profile that rises from the beginning.
    -   **Fade out:** applies an audio-driven profile that falls toward the end.
    -   **Flat:** produces constant amplitude and does not use the audio signal. This creates a clean, uniform wave and is useful for checking the other sinusoidal settings.
-   **Line Width:** controls the thickness of the rendered line.

The linear Sinusoidal mode uses the Sound Wave Maker canvas dimensions, colors, gradient settings, and Output Format options. When the Sinusoidal sub-tab is active, the sinusoidal wave is rendered instead of the conventional bars.

### Colors <!-- anchor: colors -->

The Colors sub-tab lets you create a gradient or use one solid color.

-   **Color nodes:** each Node Color button represents a color stop.
 Click it to open the color picker. The preview bar shows how the selected colors blend.
-   **Add Color Node:** adds another gradient stop. Up to 24 nodes are supported.
-   **Remove Last Node:** removes a color stop. Gradient mode keeps at least two nodes.
-   **Reverse Color Flow:** reverses the order of the gradient colors.
-   **Enable Solid Flat Color:** uses one selected color across the waveform without gradient slicing. This is faster, especially with Vertical Flow. Reverse Color Flow and gradient-slice processing are disabled in this mode.

### Output Format <!-- anchor: output-format -->

Use the separate **Output Format** workspace to choose PNG, JPG, WEBP, SVG, or PDF, configure transparency, and select a solid-color or image backdrop. See the Output Format description in the interface section and the shared settings described under Circular Waveform.

## 5. Circular Waveform <!-- anchor: circular-waveform -->

![Circular Waveform outward --- Geometry style Smooth Capsules](images/circular-waveform.png "align=center caption=alt")

Circular Waveform creates circular visualizations from audio files.
Select one of the available modes.

### Shared settings <!-- anchor: shared-settings -->

-   **Output Size:** sets the square image dimensions, from 256 to 12,000 pixels per side.
-   **Rotation:** rotates the generated artwork from 0° to 359°.

### Mode: Circular Waveform <!-- anchor: mode-circular-waveform -->

Displays waveform bars arranged around a circle.

-   **Inner Radius:** controls the size of the empty space at the centre.
-   **Outward / Inward:** determines whether bars extend away from the circular baseline, toward the centre, or in both directions. At least one direction remains selected.
-   **Waveform geometry:** uses the geometry selected in Sound Wave Maker → Waveform Style.

### Mode: Radial Spectrum <!-- anchor: mode-radial-spectrum -->

Displays audio frequency energy as radial bars arranged around a circle.

-   **Inner Radius:** controls the size of the central opening.
-   **Frequency Bands:** sets the number of frequency bands represented around the circle.
-   **Sensitivity:** controls the visual strength of the spectrum bars.
-   **Outward / Inward:** determines the direction in which the bars extend.

### Mode: Minimal Circular Waveform <!-- anchor: mode-minimal-circular-waveform -->

Draws a continuous line around a circle rather than individual bars.

-   **Base Radius:** controls the basic radius of the circular line.
-   **Wave Amplitude:** controls how far the line moves away from its base radius.
-   **Line Width:** controls the thickness of the line.

This mode does not use the waveform geometry selector or the Inward/Outward direction controls.

### Mode: Sinusoidal Wave <!-- anchor: mode-sinusoidal-wave -->

Draws a continuous sinusoidal wave around a ring. It uses the same **Oscillation Cycles**, **Amplitude**, **Compression**, **Wave Shape**, **Peak Roundness**, **Envelope**, and **Line Width** controls described in the Sound Wave Maker → Sinusoidal section.

-   **Inner Radius:** sets the inner boundary of the ring.
-   **Outer Radius:** sets the outer boundary of the ring.

The sinusoidal wave uses the circular canvas size, rotation, colors, gradient settings, and Output Format options.

### Shared colors and output settings  <!-- anchor: shared-colors-and-output-settings -->

Circular Waveform shares the color nodes, gradient direction, output format, transparency, backdrop settings, DPI, and artwork-embedding preference with Sound Wave Maker. The Vertical Flow and Horizontal Flow settings in Sound Wave Maker → Waveform Style also affect how gradient colors are applied to circular artwork.

For folder processing, outputs are placed in `Circular_Waveform_Outputs`, with source subfolders mirrored below it.
With **Generate Image Only** enabled, images are placed in `Images_only`. Different circular modes use distinct filename suffixes.

## 6. Bulk Artwork Linker <!-- anchor: bulk-artwork-linker -->

Bulk Artwork Linker pairs supported audio files (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) with **PNG, JPG, or JPEG** images in the selected folder.

It sorts the audio and image filename lists separately, then pairs files by position in those lists. Rename files so the alphabetical order matches your intended pairs before starting. The tool scans only the selected folder's top level, not its subfolders. If the numbers of audio and image files differ, it processes only the available complete pairs and records a warning.

### Image resizing <!-- anchor: image-resizing -->

The optional resizer can use a preset or custom width and height from 10 to 12,000 pixels. With aspect-ratio preservation enabled, the image is fitted inside the target canvas and padding may be added. With aspect-ratio preservation disabled, the image is stretched to the exact target dimensions. Resizing requires Pillow; if Pillow is unavailable, the original image is used.

### Audio output <!-- anchor: audio-output -->

MP3, OGG/OGA, FLAC, M4A, and AIFF/AIF outputs are written as new files with `_with_art` in the name when embedding is supported. Raw AAC inputs are placed in an M4A container with the unchanged AAC audio stream. WAV does not store embedded cover art in this workflow, so the audio and image are saved side by side. OGG/OGA and AIFF/AIF artwork embedding require Mutagen.

**Audio-SWARM never re-encodes, reprocesses, transforms, or otherwise modifies the original audio stream.** The audio output is a direct copy of the original audio data, with the artwork added separately when embedding is supported. No audio quality is lost through re-encoding because no re-encoding takes place.

Results are placed in `Merged_Tracks_Outputs`.

## 7. Video Poster <!-- anchor: video-poster -->

Video Poster pairs video files with companion artwork images and attaches the image to the video as poster artwork.

Supported video containers are **MP4, M4V, MOV, and MKV**. Supported companion images are PNG, JPG, and JPEG. The tool pairs the separately sorted video and image filename lists by position, so rename files if necessary to make the alphabetical order match the intended pairs. It processes the selected folder's top level and does not search subfolders. If the two lists contain different numbers of files, only the available complete pairs are processed and a warning is logged.

### Image resizing <!-- anchor: image-resizing-1 -->

The optional resizer uses the same preset and custom-dimension controls as Bulk Artwork Linker. Width and height can be set from 10 to 12,000 pixels. With aspect-ratio preservation enabled, the image is fitted inside the target canvas; otherwise, it is stretched to the exact dimensions.

### Video output <!-- anchor: video-output -->

Results are placed in `Video_Poster_Outputs`. The video and audio streams are copied without re-encoding; the poster image is attached to the output container.

## 8. Batch processing and output folders <!-- anchor: batch-output -->

Sound Wave Maker and Circular Waveform process folders recursively.
Their output folders preserve the source subfolder tree, so identically named files in different source folders do not collide. Bulk Artwork Linker and Video Poster process the selected folder's top level only.

-   Sound Wave Maker: `Waveform_Outputs`
-   Circular Waveform: `Circular_Waveform_Outputs`
-   Bulk Artwork Linker: `Merged_Tracks_Outputs`
-   Video Poster: `Video_Poster_Outputs`
-   Generate Image Only: `Images_only`

For a single audio file in Sound Wave Maker or Circular Waveform, the output is placed beside the source file. Before a large batch, check the selected folder and output location. Running the same job again can replace an existing output with the same name. Keep backups of important files and avoid placing unrelated input files inside generated output folders.

## 9. Resolution and performance <!-- anchor: resolution-performance -->

Canvas width and height set image dimensions in pixels. Sound Wave Maker and the image resizers allow dimensions from 10 to 12,000 pixels.
Circular artwork uses a square canvas from 256 to 12,000 pixels per side. DPI controls print-resolution metadata and does not change the pixel dimensions.

Larger images require more memory and processing time and produce larger files. A higher bar count produces more bars and can make each bar narrower. Gradient slice resolution controls the number of discrete color steps used by sliced gradient styles; more slices can create smoother transitions but may take longer.

Solid Flat Color avoids gradient-slice processing. For a first test, use a moderate image size and a small number of input files before rendering a very large batch.

## 10. Colors and geometry reference <!-- anchor: colors-geometry -->

-   **Standard Classic Bars / Rectangle:** conventional bars with flat ends.
-   **Smooth Capsules:** bars with rounded ends.
-   **Lollipop:** a narrow stem with a circular cap at its peak.
-   **Sharp Spikes:** bars taper to pointed triangular peaks.
-   **Arrow-Spear:** stems with a distinct arrow-like head.

Use **Vertical Flow** when you want color to change along each bar's height. Use **Horizontal Flow** when the gradient should move from one side of the waveform to the other. **Solid Flat Color** uses one color and avoids gradient-slice processing. Color nodes define the gradient stops; the preview shows their order.

## 11. Command-line interface <!-- anchor: command-line -->

Audio-SWARM includes a command-line interface that uses the same processing core as the desktop application. It does not open the graphical interface.

Run commands from the Audio-SWARM project directory:

`python3 -m app.cli --help`

Available commands:

-   `waveform` renders conventional waveform images from an audio file or folder.
-   `circular` renders circular waveform, radial spectrum, or minimal circular visualizations.
-   `sinusoidal` renders a linear or circular sinusoidal wave.
-   `artwork` embeds artwork into audio tracks in a folder.
-   `languages` lists the language codes available to the CLI.

Examples:
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```
Use `--lang` to select the language for CLI messages and `--quiet` to suppress routine progress messages. To see all options for a command, append `--help`, for example:

`python3 -m app.cli sinusoidal --help`

## 12. Troubleshooting <!-- anchor: troubleshooting -->

-   **No files found:** confirm the path is correct and contains a supported file type for the selected workspace.
-   **Missing artwork or incomplete pairing:** Bulk Artwork Linker and Video Poster pair separately sorted lists by position. Check filenames and the number of files in each list.
-   **Unexpected output location:** check the completion message and the workspace's output-folder name.
-   **A file was replaced:** output names can match previous runs. Back up results or move them before repeating a batch.
-   **Embedding failed:** check the application log and verify that FFmpeg is installed and can read the source file. Some audio formats also require Mutagen.
-   **Rendering is slow or memory use is high:** lower pixel dimensions, reduce the batch size, or use fewer bars and gradient slices.
-   **A language's help is missing:** Audio-SWARM falls back to `help/en.md` if the selected language's help file is not available.

If a problem persists, keep the log text and note the selected workspace, mode, file format, and settings when reporting it.

## 13. Languages and contributions <!-- anchor: languages-contributions -->

Interface translations are stored as JSON files in `languages/`. Help documents are Markdown files in `help/`, and About documents are Markdown files in `about/`. Both JSON and Markdown files use the language code as the filename, for example `en.md` = English, `fr.md` = French, or `ja.md` = Japanese.

To contribute a translation, you can do it directly in the Audio-SWARM user interface in Help / About / Translate -\> Translation's tab.

## 14. Audio-SWARM's translation tool <!-- anchor: translation-tool -->

[Submit your translation on GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

The Translation tool allows you to translate Audio-SWARM into another language, or correct an existing translation, directly from the application, which also allows you to check immediately if the length of a translated function is not too long. And you do not need to edit JSON files manually.

![The translation tool inside Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Creating a translation <!-- anchor: creating-a-translation -->

Click **New Translation** to create a translation project.

A dialog will appear with two language selectors:

![Create a new translation](images/new-translation.jpg "align=center caption=alt")

-   **Translate from:** The original language you want to translate from. English is recommended, but you can select another language.
 This list contains only languages for which a translation already exists in Audio-SWARM.
-   **Translate to:** The language you want to translate into. The list contains 172 languages available in the language dictionary. I used ISO 639-1 (two-letter language codes) for the Audio-SWARM language list. One exception: `tw` is not an official ISO 639-1 language code. I used it as a custom code for Traditional Chinese, rather than zh-TW or zh-Hant. For simplicity, I kept the two-letter code system for the language list and deferred three-letter codes such as `pcm`.

Once you have selected both languages, click **OK** to create the translation.

Audio-SWARM creates a new language file based on a copy of the selected source language. This means the new translation initially contains the original text, including special characters, emojis, line breaks, and variables such as `{filename}` or `{value}`. Nothing is automatically removed or replaced.

The new language is then added to your translation projects.

### Translation interface <!-- anchor: translation-interface -->

The editor displays two columns:

-   **Left column --- Source:** Displays the original text from the language selected in the **Translate from** field. This column is your reference and cannot be modified. You can select words or sentences and use %% Ctrl %% + %% C %% to copy text if you accidentally erased something in the other column that shouldn't have been removed. However, that is the only action you can perform in this column.

-   **Right column --- Translation:** The text from your target language file. This is where you write or correct your translations.

Each entry corresponds to the same entry in the source language.
Sections are separated to make the text easier to navigate.

Click a translation entry to edit it. You can select, copy, and pastetext between the two columns when needed.

### Important! <!-- anchor: important -->

-   **Keep special elements such as `{variables}`, `\\n`, punctuation, and other formatting markers intact** whenever they are required by the original text. These elements may be used by Audio-SWARM and must not be accidentally removed.

#### You can leave entries untranslated and return to them later by clicking the "Save" button.

### Translation projects <!-- anchor: translation-projects -->

The project list contains the languages you have created or are currently working on.

![Translation projects](images/translation-project.jpg "align=center caption=alt")

If you work on several translations, select the language you want to edit from the project list. You can switch between projects without creating a new translation each time.

Your translations are saved in their respective language files, so each project remains separate.

### The three buttons at the bottom <!-- anchor: the-three-buttons-at-the-bottom -->

**New Translation**

Creates a new translation project. Choose the source language in **Translate from:** and the destination language in **Translate to:**.
The destination language file is created from the source language file and registered as a translation project.

**Save Translation**

Saves your current translation to its language file. You can save your work at any time, even if the translation is incomplete.

It is recommended to save regularly while translating.

**Reload GUI**

Reloads the Audio-SWARM interface using the language of the translation project **currently selected.**

This button is particularly useful while translating because it allows you to see your work in the actual application, rather than relying only on the text displayed in the editor.

For example, you can:

1.  Translate several entries.
2.  Click **Save Translation**.
3.  Click **Reload GUI**.
4.  Audio-SWARM switches its interface to the language you are translating.
5.  Check menus, buttons, tabs, labels, and other interface elements to see how your translations look in their real context.

This is a live preview of your translation within Audio-SWARM. It can help you identify wording that is too long, unclear, incorrect, or unsuitable for the interface.

**Important:** Reload GUI changes the language currently displayed by Audio-SWARM. If your translation is incomplete, untranslated entries may still appear in the original language. This is normal and allows you to continue using the application while translating. **Do not delete any entries before clicking "Save"!** If you do, parts of the GUI will be left without text when you click "Reload the GUI" in the language you are translating.

You can return to another language through the language selection/reload mechanism near the "Theme".

### Tips for translators <!-- anchor: tips-for-translators -->

-   You do not need to translate everything in one session.
-   Save your work regularly.
-   Use Reload GUI to check your translations in context.
-   Prefer clear, natural, concise wording suitable for software interfaces.
-   Avoid unnecessarily long translations for buttons, tabs, and labels.
-   Do not modify variables, formatting markers, or special characters unless you know they are intended to change.
-   If a translation looks strange in the application, return to the editor, correct it, save, and reload again.

## [Submit your translation](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

If you would like to contribute your translation to Audio-SWARM, you are welcome to send me your translated language file.

1.  **Locate your translation file.** Open the Audio-SWARM installation folder and find the **`languages`** folder (visible alongside `main.py` and the Audio-SWARM launcher). Open it and locate the file bearing the **two-letter code of the language you translated** (e.g., `fr` for French, `de` for German, `ja` for Japanese). File extensions such as `.json` may not be visible, depending on your operating system settings.
2.  Visit the [**Audio-SWARM GitHub Discussions page**](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3.  Open the translation submission discussion and attach your file to your comment.

You do not need to modify the source code or submit a pull request.

You are welcome to use a pseudonymous GitHub account if you prefer not to disclose your real identity.

All contributions are welcome. Thank you for helping make Audio-SWARM available to more people!

Thank you for helping make Audio-SWARM available to more people.

## Translate the Help file <!-- anchor: translate-the-help-file -->

**copy the English file from the `help` folder**, translate its prose and headings, and save it using the correct language code. Keep Help HTML anchor comments and table-of-contents targets unchanged so section links continue to work. Save as UTF-8!

Do not translate filenames, code examples, setting identifiers, or folder names when they must match the actual application. Keep translations aligned with the English master and report unclear wording or outdated behavior. If a language-specific Help or About file is missing, Audio-SWARM falls back to the corresponding English document.

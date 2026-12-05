# **Audio-SWARM CLI: Command reference**

Starting from version Alpha 7: The current CLI has four commands:

1. `waveform`
2. `circular`
3. `artwork`
4. `languages`
```
python3 -m app.cli waveform  <file-or-folder> [options]
python3 -m app.cli circular  <file-or-folder> [--mode waveform|spectrum|minimal] [options]
python3 -m app.cli artwork   <folder>          # pair tracks with images, embed cover art
python3 -m app.cli languages
```

It uses the same processing `app.core` engine as the graphical application. The CLI itself is implemented in `app/cli.py`.

## **1. General syntax**

```
python3 -m app.cli [GLOBAL OPTIONS] COMMAND [OPTIONS]
```

Display general help:

```
python3 -m app.cli --help
```

Global options:

| Option         | Default  | Description                                                      |
| -------------- | -------- | ---------------------------------------------------------------- |
| `--lang CODE`  | `en`     | Language used for CLI messages                                   |
| `--quiet`      | Disabled | Suppress processing messages, retaining errors and final summary |
| `-h`, `--help` |          | Display help                                                     |

**Important:** Global options must appear before the command.

Example:

```
python3 -m app.cli --lang fr --quiet waveform song.mp3
```

## **2. Waveform command**

Help:
```
python3 -m app.cli waveform --help
```

Generate waveform artwork from an audio file or directory.

```
python3 -m app.cli waveform SOURCE [OPTIONS]
```

Example:

```
python3 -m app.cli waveform "/home/user/Music"
```

### **Dimensions and resolution**

| Option     | Default | Description               |
| ---------- | ------- | ------------------------- |
| `--width`  | 1920    | Output width in pixels    |
| `--height` | 1080    | Output height in pixels   |
| `--dpi`    | 100     | Output resolution         |
| `--bars`   | 135     | Number of waveform bars   |
| `--slices` | 25      | Number of gradient slices |

### **Export formats**

| Option            | Default | Description   |
| ----------------- | ------- | ------------- |
| `--format FORMAT` | PNG     | Output format |

Supported values:

- `PNG`
- `JPG`
- `WEBP`
- `SVG`
- `PDF`

The format argument is case-insensitive.

Examples:

```
python3 -m app.cli waveform song.mp3 --format PNG
python3 -m app.cli waveform song.mp3 --format WEBP
python3 -m app.cli waveform song.mp3 --format SVG
python3 -m app.cli waveform song.mp3 --format PDF
```

### **Waveform geometry**

| Option       | Available values                                | Default   |
| ------------ | ----------------------------------------------- | --------- |
| `--geometry` | Rectangle, Capsule, Lollipop, Spike, ArrowSpear | Rectangle |

Examples:

```
python3 -m app.cli waveform song.mp3 --geometry Capsule
python3 -m app.cli waveform song.mp3 --geometry Lollipop
python3 -m app.cli waveform song.mp3 --geometry Spike
```

### **Gradient direction**

| Option        | Available values     | Default    |
| ------------- | -------------------- | ---------- |
| `--direction` | Horizontal, Vertical | Horizontal |

```
python3 -m app.cli waveform song.mp3 --direction Vertical
```

### **Gradient colors**

| Option      | Default          | Description                             |
| ----------- | ---------------- | --------------------------------------- |
| `--colors`  | Default gradient | Comma-separated hexadecimal color stops |
| `--solid`   | Disabled         | Use only the first gradient color       |
| `--reverse` | Disabled         | Reverse the gradient                    |

Example:

```
python3 -m app.cli waveform song.mp3 \
    --colors "#00FF00,#FFFF00,#FF0000"
```

Solid color:

```
python3 -m app.cli waveform song.mp3 \
    --colors "#00FF00" \
    --solid
```

Reverse gradient:

```
python3 -m app.cli waveform song.mp3 \
    --colors "#00FF00,#FF0000" \
    --reverse
```

### **Background color and transparency**

| Option          | Default   | Description                              |
| --------------- | --------- | ---------------------------------------- |
| `--background`  | `#404040` | Background color                         |
| `--transparent` | Disabled  | Transparent background; supported by PNG |

Example:

```
python3 -m app.cli waveform song.mp3 \
    --background "#202020"
```

Transparent PNG:

```
python3 -m app.cli waveform song.mp3 --transparent
```

JPG does not support transparency, so the transparency setting is ignored for JPG.

## **3. Background image and pattern**

This is one of the more extensive parts of the current CLI.

| Option                    | Default  | Description                                                |
| ------------------------- | -------- | ---------------------------------------------------------- |
| `--background-image PATH` | None     | Image placed behind the waveform                           |
| `--background-fit`        | `fill`   | Background placement mode                                  |
| `--tile-columns`          | 8        | Number of tiles across                                     |
| `--tile-spacing`          | 0        | Gap between tiles, as a percentage of tile width           |
| `--tile-opacity`          | 100      | Pattern opacity, from 0 to 100                             |
| `--tile-keep-proportions` | Disabled | Preserve original image proportions and center the pattern |

Two background placement modes are available:

- `fill`: Image covers the entire canvas, using a centered crop.
- `tile`: Image is repeated across the canvas as a pattern.

### **Fill example**

```
python3 -m app.cli waveform song.mp3 \
    --background-image background.jpg \
    --background-fit fill
```

### **Repeating pattern**

```
python3 -m app.cli waveform song.mp3 \
    --background-image background.jpg \
    --background-fit tile \
    --tile-columns 8
```

### **Pattern with spacing**

```
python3 -m app.cli waveform song.mp3 \
    --background-image background.jpg \
    --background-fit tile \
    --tile-columns 6 \
    --tile-spacing 5
```

### **Pattern with reduced opacity**

```
python3 -m app.cli waveform song.mp3 \
    --background-image background.jpg \
    --background-fit tile \
    --tile-columns 8 \
    --tile-opacity 50
```

### **Preserve image proportions**

```
python3 -m app.cli waveform song.mp3 \
    --background-image background.jpg \
    --background-fit tile \
    --tile-columns 8 \
    --tile-keep-proportions
```

**Important:** `--tile-keep-proportions` preserves the image proportions and centers the pattern, potentially leaving margins. Without it, the tile layout adjusts row heights to fill the canvas.

The tile algorithm is implemented in `app/core/backdrop.py`, not in the CLI.

## **4. Image-only and embedding options**

| Option            | Default  | Description                                            |
| ----------------- | -------- | ------------------------------------------------------ |
| `--image-only`    | Disabled | Generate images without embedding them into audio      |
| `--discard-image` | Disabled | Remove the standalone image after successful embedding |

Examples:

Generate images only:

```
python3 -m app.cli waveform song.mp3 --image-only
```

Generate images and retain standalone artwork:

```
python3 -m app.cli waveform song.mp3
```

Discard standalone artwork after embedding:

```
python3 -m app.cli waveform song.mp3 --discard-image
```

**Format limitations:**

- PNG and JPG can be embedded using the existing audio artwork handlers.
- WEBP, SVG and PDF are standalone export formats. The current CLI does not automatically force `--image-only` for these formats.
- JPG cannot preserve transparency.
- When image-only mode is selected, audio embedding is skipped.

## **5. Circular command**

Help:
```
python3 -m app.cli circular --help
```

Generate circular visualizations.

```
python3 -m app.cli circular SOURCE [OPTIONS]
```

The circular command accepts all the waveform options described above, plus one additional option:

| Option   | Available values                  | Default    |
| -------- | --------------------------------- | ---------- |
| `--mode` | `waveform`, `spectrum`, `minimal` | `waveform` |

### **Circular waveform**

```
python3 -m app.cli circular song.mp3
```

### **Circular spectrum**

```
python3 -m app.cli circular song.mp3 --mode spectrum
```

### **Minimal circular visualization**

```
python3 -m app.cli circular song.mp3 --mode minimal
```

### **Circular SVG export**

```
python3 -m app.cli circular song.mp3 \
    --mode waveform \
    --format SVG
```

### **Circular spectrum with background pattern**

```
python3 -m app.cli circular song.mp3 \
    --mode spectrum \
    --background-image texture.jpg \
    --background-fit tile \
    --tile-columns 6 \
    --tile-opacity 70
```

The circular rendering algorithm is handled by `ProcessingEngine.render_circular_batch()` in `app/core/engine.py`.

## **6. Artwork command**

Help:
```
python3 -m app.cli artwork --help
```

Embed existing artwork into audio files.

```
python3 -m app.cli artwork SOURCE
```

Example:

```
python3 -m app.cli artwork "/home/user/Music/Album"
```

The current CLI implementation uses the same folder for audio files and artwork images.

## 7. **Sinusoidal command**

Help:

```bash
python3 -m app.cli sinusoidal --help
```

Generate sinusoidal waveform artwork from an audio file or directory.

```bash
python3 -m app.cli sinusoidal SOURCE [OPTIONS]
```

The `sinusoidal` command supports both linear and circular waveform generation through the `--wave-mode` option.

### **Wave mode**

| Option       | Available values | Default |
| ------------ | ---------------- | ------- |
| `--wave-mode` | `linear`, `circular` | `linear` |

**Linear Sinusoidal:**

```bash
python3 -m app.cli sinusoidal song.mp3
```

**Circular Sinusoidal:**

```bash
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular
```

### **Oscillation settings**

| Option          | Default | Description |
| --------------- | ------- | ----------- |
| `--cycles`      | 24      | Number of full oscillations (1-1000) |
| `--amplitude`   | 0.6     | Wave height as a fraction of available space (0.01-1.0) |
| `--compression` | 0.0     | Controls oscillation compression. Positive values squeeze toward the centre; negative values squeeze toward the ends (-1.0 to 1.0). |

**Examples:**

Increase oscillation density:

```bash
python3 -m app.cli sinusoidal song.mp3 --cycles 60
```

Increase amplitude:

```bash
python3 -m app.cli sinusoidal song.mp3 --amplitude 0.9
```

Apply compression:

```bash
python3 -m app.cli sinusoidal song.mp3 --compression 0.6
```

Use negative compression:

```bash
python3 -m app.cli sinusoidal song.mp3 --compression -0.6
```

### **Wave shape and roundness**

| Option         | Default | Description |
| -------------- | ------- | ----------- |
| `--wave-shape` | `sine`  | Base wave shape |
| `--roundness`  | 0.5     | Peak roundness, from sharp (0.0) to fully rounded (1.0) |

Available wave shapes are defined by the application.

**Examples:**

Use a sawtooth wave:

```bash
python3 -m app.cli sinusoidal song.mp3 --wave-shape sawtooth
```

Sharper peaks:

```bash
python3 -m app.cli sinusoidal song.mp3 --roundness 0.2
```

Fully rounded peaks:

```bash
python3 -m app.cli sinusoidal song.mp3 --roundness 1.0
```

Combine shape and oscillation settings:

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-shape sawtooth \
    --roundness 0.2 \
    --cycles 40
```

### **Amplitude envelope**

| Option       | Default | Description |
| ------------ | ------- | ----------- |
| `--envelope` | `audio` | Controls amplitude variation along the waveform |

Available envelope types are defined by the application.

All envelope types except `flat` follow the loudness of the audio track. The `flat` envelope maintains constant amplitude.

**Examples:**

Use the audio envelope:

```bash
python3 -m app.cli sinusoidal song.mp3 --envelope audio
```

Use a bell-shaped envelope:

```bash
python3 -m app.cli sinusoidal song.mp3 --envelope bell
```

Use constant amplitude:

```bash
python3 -m app.cli sinusoidal song.mp3 --envelope flat
```

### **Line width**

| Option        | Default | Description |
| ------------- | ------- | ----------- |
| `--line-width` | 2.0    | Wave line width in points (0.25-32) |

Example:

```bash
python3 -m app.cli sinusoidal song.mp3 --line-width 3.5
```

### **Circular settings**

The following options apply only when `--wave-mode circular` is selected.

| Option          | Default | Description |
| --------------- | ------- | ----------- |
| `--inner-radius` | 0.35   | Inner edge of the ring, as a fraction of the canvas half-size |
| `--outer-radius` | 0.85   | Outer edge of the ring, as a fraction of the canvas half-size |
| `--size`         | 2000   | Square output image size in pixels |
| `--rotation`     | 0      | Rotation of the waveform in degrees |

**Examples:**

Adjust the inner and outer radii:

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-mode circular \
    --inner-radius 0.4 \
    --outer-radius 0.9
```

Change circular image size:

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-mode circular \
    --size 3840
```

Rotate the waveform:

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-mode circular \
    --rotation 45
```

### **Combining settings**

All sinusoidal settings can be combined with the general rendering options described earlier in this document.

**Linear Sinusoidal with custom gradient:**

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-mode linear \
    --cycles 60 \
    --amplitude 0.8 \
    --colors "#00FF00,#FFFF00,#FF0000"
```

**Circular Sinusoidal with compression and custom background:**

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-mode circular \
    --cycles 80 \
    --compression 0.6 \
    --inner-radius 0.4 \
    --outer-radius 0.9 \
    --background "#202020"
```

**Circular Sinusoidal with background image and WEBP export:**

```bash
python3 -m app.cli sinusoidal song.mp3 \
    --wave-mode circular \
    --background-image texture.jpg \
    --format WEBP \
    --size 3840
```

**Batch processing:**

```bash
python3 -m app.cli sinusoidal ./Music \
    --wave-mode linear \
    --cycles 40 \
    --envelope audio
```

The command uses the same processing core as the graphical application. General rendering options, including dimensions, gradients, backgrounds, export formats and image-only processing, are also available.

For the complete list of shared rendering options, see the preceding sections of this document.

### **Matching rules**

1. Audio files are sorted alphabetically, without regard to case.
2. Supported images are sorted alphabetically, without regard to case.
3. Images and audio files are paired sequentially.
4. If the number of images differs from the number of audio files, only available pairs are processed.
5. The original artwork embedding routines are reused.

Supported image formats:

- PNG
- JPG
- JPEG

Supported audio formats:

- MP3
- OGG
- OGA
- Opus
- FLAC
- M4A
- AAC
- AIFF
- AIF
- WAV

**WAV limitation:** WAV does not have a portable embedded-cover convention in this implementation. Audio and artwork are copied alongside each other instead.

AAC output is written as M4A.

The CLI currently does not expose individual artwork resizing, dimensions, JPEG quality or image-folder selection options.

## **8. Languages command**

Help:
```
python3 -m app.cli languages --help
```

Display available translation languages.

```
python3 -m app.cli languages
```

The output contains language codes and their corresponding names.

To use a particular language:

```
python3 -m app.cli --lang fr waveform song.mp3
```

The language setting applies to CLI messages, not to the exported artwork itself.

## **9. Complete option reference**

For convenience, here is the consolidated list of options defined in the current `app/cli.py`.

| Option                    | Default          | Applies to                         |
| ------------------------- | ---------------- | ---------------------------------- |
| `--lang`                  | en               | Global                             |
| `--quiet`                 | False            | Global                             |
| `--width`                 | 1920             | Waveform, Circular, Sinusoidal     |
| `--height`                | 1080             | Waveform, Circular, Sinusoidal     |
| `--dpi`                   | 100              | Waveform, Circular, Sinusoidal     |
| `--bars`                  | 135              | Waveform, Circular, Sinusoidal     |
| `--slices`                | 25               | Waveform, Circular, Sinusoidal     |
| `--format`                | PNG              | Waveform, Circular, Sinusoidal     |
| `--background-image`      | None             | Waveform, Circular, Sinusoidal     |
| `--background-fit`        | fill             | Waveform, Circular, Sinusoidal     |
| `--tile-columns`          | 8                | Waveform, Circular, Sinusoidal     |
| `--tile-spacing`          | 0                | Waveform, Circular, Sinusoidal     |
| `--tile-opacity`          | 100              | Waveform, Circular, Sinusoidal     |
| `--tile-keep-proportions` | False            | Waveform, Circular, Sinusoidal     |
| `--geometry`              | Rectangle        | Waveform, Circular, Sinusoidal     |
| `--direction`             | Horizontal       | Waveform, Circular, Sinusoidal     |
| `--colors`                | Default gradient | Waveform, Circular, Sinusoidal     |
| `--solid`                 | False            | Waveform, Circular, Sinusoidal     |
| `--reverse`               | False            | Waveform, Circular, Sinusoidal     |
| `--background`            | #404040          | Waveform, Circular, Sinusoidal     |
| `--transparent`           | False            | Waveform, Circular, Sinusoidal     |
| `--image-only`            | False            | Waveform, Circular, Sinusoidal     |
| `--discard-image`         | False            | Waveform, Circular, Sinusoidal     |
| `--mode`                  | waveform         | Circular only                      |
| `--wave-mode`             | linear           | Sinusoidal only                    |
| `--cycles`                | 24               | Sinusoidal only                    |
| `--amplitude`              | 0.6              | Sinusoidal only                    |
| `--compression`           | 0.0              | Sinusoidal only                    |
| `--wave-shape`            | sine             | Sinusoidal only                    |
| `--roundness`              | 0.5              | Sinusoidal only                    |
| `--envelope`               | audio            | Sinusoidal only                    |
| `--line-width`             | 2.0              | Sinusoidal only                    |
| `--inner-radius`           | 0.35             | Sinusoidal circular only           |
| `--outer-radius`           | 0.85             | Sinusoidal circular only           |
| `--size`                   | 2000             | Sinusoidal circular only           |
| `--rotation`               | 0                | Sinusoidal circular only           |

**Note:** The shared rendering options are accepted by all three rendering commands. Some options only affect particular rendering modes. For example, `--width` and `--height` do not determine the size of circular images; the sinusoidal circular mode uses `--size`.

# **10. Developer integration: Python API**

The CLI is only one interface to Audio-SWARM. Developers can also import its processing engine directly.

**Main files:**

| File                          | Responsibility                                   |
| ----------------------------- | ------------------------------------------------ |
| `app/cli.py`                  | CLI commands and argument parsing                |
| `app/cli_help.py`             | CLI help text and examples                       |
| `app/core/engine.py`          | Processing engine and rendering orchestration    |
| `app/core/models.py`          | Waveform, artwork and result data models         |
| `app/core/options.py`         | Shared option definitions                        |
| `app/core/render_params.py`   | Rendering parameters                             |
| `app/core/legacy_renderer.py` | Connects settings to existing rendering routines |
| `app/core/waveform.py`        | Waveform processing                              |
| `app/core/sinusoidal.py`      | Sinusoidal waveform parameters and processing    |
| `app/core/backdrop.py`        | Background images and repeating patterns         |
| `app/core/audio.py`           | Audio decoding                                   |
| `app/core/artwork.py`         | Artwork preparation and embedding                |
| `app/core/files.py`           | Audio and image discovery                        |
| `app/core/process.py`         | External process execution                       |
| `app/core/i18n.py`            | Translation system                               |
| `app/core/paths.py`           | Application paths                                |
| `app/core/settings.py`        | Settings and gradient utilities                  |
| `app/core/progress.py`        | Processing progress messages                     |
| `app/core/video.py`           | Video-related processing                         |

### **Example: Using the engine directly**

```python
from app.core.engine import ProcessingEngine
from app.core.models import WaveformSettings

engine = ProcessingEngine()

settings = WaveformSettings(
    width=3840,
    height=2160,
    dpi=100,
    bars=135,
    output_format="PNG",
    background_color="#202020",
    gradient_stops=(
        "#00FF00",
        "#FFFF00",
        "#FF0000",
    ),
    generate_image_only=True,
)

result = engine.render_batch(
    "/home/user/Music",
    settings,
)

print(f"Successful: {result.succeeded}")
print(f"Failed: {result.failed}")

for item in result.results:
    if not item.success:
        print(item.source, item.message)
```

### **Available engine methods**

```python
engine.render_batch(
    source,
    settings,
)

engine.render_circular_batch(
    source,
    settings,
    mode="waveform",
)

engine.merge_artwork_batch(
    source,
    artwork_source,
    settings=None,
)
```

The Python API also supports progress and cancellation callbacks, which are not exposed as command-line options.

# **11. Output directory structure**

The processing engine determines output locations.

**Waveform and Circular:**

For folder processing:

```
Music/
├── song1.mp3
├── song2.flac
│
├── Waveform_Outputs/
│   ├── song1.png
│   └── song2.png
│
└── Circular_Waveform_Outputs/
    ├── song1.png
    └── song2.png
```

**Image-only processing:**

```
Music/
└── Images_only/
    ├── song1.svg
    └── song2.webp
```

**Artwork:**

```
Music/
├── song1.mp3
├── song1.png
├── song2.flac
├── song2.png
│
└── Merged_Tracks_Outputs/
    ├── song1.mp3
    └── song2.flac
```

When a single audio file is processed, waveform and circular output is placed alongside that file. Folder processing preserves the source directory structure.

# **12. Requirements for developers**

The CLI does not import Tkinter. Developers can use the processing core without installing or launching the graphical interface.

The main external dependencies include:

- Python
- FFmpeg
- NumPy
- Pillow
- Matplotlib
- Mutagen

FFmpeg must be accessible through the system PATH.

## **13. Current CLI limitations**

1. No custom output-directory argument.
2. No CLI options for artwork resizing or JPEG quality.
3. No CLI options for video processing.
4. No CLI progress callback or cancellation support.
5. The CLI does not expose every control available in the desktop application.

**One particularly important distinction:** The GUI and CLI share the rendering engine, but they do not expose identical controls. Developers adapting the project should not assume that every desktop option has a corresponding command-line argument.

Slowly but surely, the bird builds its nest. 😄

# Audio-SWARM — Development Roadmap

Here’s a look at what I’m building next for Audio-SWARM! Plans shift as things evolve, so treat this as a living list rather than set-in-stone promises. 

## On Deck for Alpha 0.7 (finishing testing)

Features planned for upcoming releases ( [×] = done for the next release ).

- [×] **CLI & Front Ends:** Audio-SWARM supports both a graphical user interface (GUI) and a command-line interface (CLI), sharing the same processing core.  
The CLI includes built-in terminal `--help` and can be extended with additional commands. See **[CLI-front-end.md](CLI-front-end.md)** for details.

- [×] **Full GUI Separation:** This whole project started as a tiny Python script that quickly grew out of hand. I then added a simple GUI because the terminal output was becoming a bit too verbose. I've refactored it twice, but wasn't entirely happy with the results. I think I've finally got it right: the GUI is now fully separated.

- [×] **Vector Export:** Added SVG and PDF export support for scalable, high-quality waveform artwork and professional printing.

- [×] **WebP Export:** Why not? It's much like JPEG, but with transparency support and a better compression-to-quality ratio.

- [×] **Backdrop Image:** There's a new "Pick Backdrop Image" button below "Pick Backdrop Solid Color", along with a "Remove Backdrop Image" button. It works with all supported formats, in both waveform and circular modes. The image is scaled to fill the canvas and cropped from the center, so it never gets stretched.

- [×] **Tile / Pattern:** Added options to use the imported background image as a repeating pattern, with adjustable settings.

- [×] **Output Format:** Moved to the left panel to make important export options more accessible and easier for users to find.

- [×] **Drag 'n' Drop Image:** Added the ability to drag and drop an image directly into the Output Format tab, for those who prefer not to use the "Pick Backdrop Image" button.

- [×] **Dialogs:** Fixed a few issues with the default dialog windows. They now remember their size and position.

- [ ×] **Sinusoidal Waveform:** Introduce sinusoidal waveform styles in both Sound Wave Maker and Circular Waveform. I think I went a bit ballistic with these two new features (Linear and Circular).

- [×] **Bugs:** Fixed quite a few bugs. I'm sure I introduced a few new ones along the way, though. Maybe they could become features! 😄

Embedded cover art: Audio files can only embed PNG or JPG covers safely. With WebP, SVG or PDF selected, the app writes your chosen file as the standalone image and embeds a temporary PNG copy.

## In the pipeline Alpha 7+

- [ ] **Standalone Binaries:** Provide downloadable packages for each operating system:
    - Linux: `.AppImage` and/or `.deb`
    - Windows: `.exe`
    - macOS: `.dmg`
    
- [ ] **Complete User Interface Rebuild:** My son told me, "Papa, it looks old." So I showed him a few ideas, and he said, "Yes, one like that!" Well, I guess I know who's in charge now! 😜


- [ ] **Pre-Made Disc Labels:** Add ready-to-use label templates for MiniDisc, CD, Mini CD, DVD, Blu-ray, vinyl records in various sizes and speeds, Flexi Discs, Shellac Records and Acetate Discs.

*Non-exhaustive list:*

- MiniDisc
- CD (120 mm)
- Mini CD (80 mm)
- DVD (120 mm)
- Mini DVD (80 mm)
- Blu-ray Disc (120 mm)
- Mini Blu-ray Disc (80 mm)
- Vinyl Record 12" (305 mm): 33⅓, 45 and 78 RPM
- Vinyl Record 10" (254 mm): 33⅓, 45 and 78 RPM
- Vinyl Record 7" (178 mm): 33⅓ and 45 RPM
- Vinyl Record 5" (127 mm)
- Flexi Disc
- Shellac Record
- Acetate / Lacquer Disc

## Polishing & Tweaks

Existing features and components that need further development.

- [ ] **GUI Redesign:** The current user interface needs significant improvement. Several design ideas are being considered, potentially leading to a complete GUI refactoring.
- [ ] **Vertical Waveform Gradient:** Improve gradient rendering quality and processing speed.

## Bug Squashing

Known issues and bugs scheduled for investigation or correction.

- [ ] **Bug Reports:** Found a bug? Please report it through the [GitHub Issues](https://github.com/PatLabGit/Audio-SWARM/issues) page.

## Ideas & Brainstorming

Ideas and features being evaluated. These are not confirmed commitments.

### Visualization & Artwork Customization
- [ ] **Interactive Audio Preview:** Allow users to move the playback position (playhead) to explore different sections of a track and preview how the waveform visualization changes.
- [ ×] **Background Image Support:** Allow users to import an image as a background for their waveform artwork, with options for positioning, scaling and fitting.
- [ ] **Additional Waveform Styles:** Expand the selection of available waveform shapes and visualization styles.

### Audio Visualization
- [ ] **Frequency-Based Visualization:** Additional visualization modes based on frequency distribution rather than amplitude alone.
- [ ] **Spectral Centroid:** Visual representation of the audio's spectral brightness.
- [ ] **Tempo & Beat Density:** Visualizations driven by rhythm, tempo and beat activity.
- [ ] **Harmonic Visualization:** Explore ways to represent harmonic content and tonal characteristics.
- [ ] **Stereo Comparison:** Additional ways to visualize differences between left and right audio channels.

### Workflow & Customization
- [ ] **Custom Presets:** Save and reload personal configurations for waveform styles, colours, gradients and rendering settings.
- [ ] **Export Presets:** Ready-to-use settings for common resolutions, aspect ratios and printing formats.
- [ ] **Visualization Templates:** Predefined combinations of rendering styles and colour schemes.
- [ ] **Batch Processing Profiles:** Save different processing configurations for repeated batch operations.

### Additional Possibilities
- [ ] **Audio Information Panel:** Display technical information such as duration, sample rate, channels, bitrate and peak levels.
- [ ] **Enhanced Preview Controls:** More control over preview scaling, positioning and comparison.
- [ ] **Command-Line Interface:** Allow selected Audio-SWARM operations to be launched from a terminal or external scripts.

---

*This roadmap is maintained as development progresses. Priorities and plans may change.*

"""Bridge that executes the original Audio-SWARM render/embedding code.

The rendering formulas, slice loops, geometry paths and metadata-writing helpers are
kept verbatim in ``LegacyRenderCore`` (see ``engine.py``). This adapter is the "render
host" those routines are called with: it resolves ``WaveformSettings`` into an immutable
``RenderParams`` and supplies the logging (``write_system_log``) and translation (``tr``)
callbacks. Nothing here knows about any front end.
"""
from __future__ import annotations

from dataclasses import replace
from pathlib import Path
import shutil
import tempfile
import re
from matplotlib.colors import LinearSegmentedColormap

from .options import CircularMode, image_extension
from .render_params import RenderParams


def _core():
    """Return LegacyRenderCore lazily: engine.py imports this module, so a
    top-level import here would be circular."""
    from .engine import LegacyRenderCore
    return LegacyRenderCore


def _embedded_suffix(audio_path):
    """Extension of the "<name>_with_art" file the core actually writes (.oga -> .ogg, .aac -> .m4a)."""
    from .engine import _EMBED_EXT
    ext = Path(audio_path).suffix.lower()
    return _EMBED_EXT.get(ext, ext)


class LegacyRendererAdapter:
    def __init__(self, settings, logger=None, single_file=False, popup=None, translator=None):
        self.settings = settings
        self.single_file = bool(single_file)
        self.logger = logger or (lambda _message: None)
        self.popup = popup
        self.translator = translator or (lambda text: text)
        self._batch_log_context = None
        self._batch_circular_mode = None
        self.output_stem = None  # set per track by the batch loop when two sources share a final name
        self.params = RenderParams.from_settings(settings)

    def tr(self, text):
        return self.translator(text)

    def set_batch_log_context(self, source_path, audio_path, circular_mode=None):
        """Set per-track context for batch logs so recursive/duplicate names are identifiable."""
        if self.single_file:
            self._batch_log_context = None
            self._batch_circular_mode = circular_mode
            return
        source_path, audio_path = Path(source_path), Path(audio_path)
        try:
            relative = audio_path.relative_to(source_path) if source_path.is_dir() else audio_path.name
        except ValueError:
            relative = audio_path.name
        self._batch_log_context = str(relative)
        self._batch_circular_mode = circular_mode

    def write_system_log(self, message):
        message = str(message)
        if not self.single_file:
            # The batch adapter renames the intermediate *_with_art outputs to the
            # source stem after embedding. Log the final batch filename instead.
            if self.output_stem and ("Embedded artwork" in message or "M4A file" in message):
                # Show the disambiguated final name (e.g. track_aac.m4a), not the clashing one.
                original_stem = self.output_stem.rsplit("_", 1)[0]
                message = message.replace(f"{original_stem}_with_art", self.output_stem)
            message = message.replace("_with_art", "")
            # Circular renderers also log their intermediate mode suffix, while
            # batch output images are normalized to the source stem.
            if message.startswith("📸 Circular image generated:"):
                mode_suffix = {
                    CircularMode.WAVEFORM: "_circular",
                    CircularMode.SPECTRUM: "_radial_spectrum",
                    CircularMode.MINIMAL: "_minimal_circular",
                    CircularMode.SINUSOIDAL: "_sinusoidal_circular",
                }.get(self._batch_circular_mode, "_circular")
                if mode_suffix:
                    message = re.sub(
                        re.escape(mode_suffix) + r"(?=\.[^.]+$)",
                        "",
                        message,
                    )
            if self._batch_log_context:
                message = f"[{self._batch_log_context}] {message}"
        self.logger(message)

    def show_themed_popup(self, title, message, kind="info"):
        if self.popup is not None:
            self.popup(title, message, kind)
        else:
            self.logger(f"{title}: {message}")

    def _embed_ogg_waveform_artwork(self, *args, **kwargs):
        return _core()._embed_ogg_waveform_artwork(self, *args, **kwargs)

    def _embed_aiff_waveform_artwork(self, *args, **kwargs):
        return _core()._embed_aiff_waveform_artwork(self, *args, **kwargs)

    def _embed_waveform_artwork_with_ffmpeg(self, *args, **kwargs):
        return _core()._embed_waveform_artwork_with_ffmpeg(self, *args, **kwargs)

    def render_waveform(self, audio_path: str | Path, output_dir: str | Path):
        from matplotlib import pyplot as plt
        from .models import ProcessingResult

        audio_path, output_dir = Path(audio_path), Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        settings = self.settings
        stops = list(self.params.color_nodes)
        cmap = LinearSegmentedColormap.from_list("user_grad", stops)
        scratch_dir = Path(tempfile.mkdtemp(prefix=".swarm_single_", dir=output_dir)) if self.single_file else output_dir
        try:
            try:
                _core().execute_single_waveform_render(
                    self, str(audio_path), str(scratch_dir), cmap, self.params
                )
            except Exception as exc:
                if self.single_file:
                    shutil.rmtree(scratch_dir, ignore_errors=True)
                return ProcessingResult(audio_path, None, False, str(exc))
            finally:
                plt.close("all")

            suffix = "." + image_extension(getattr(settings, "output_format", "PNG"))
            image_path = scratch_dir / f"{audio_path.stem}{suffix}"
            embedded = scratch_dir / f"{audio_path.stem}_with_art{_embedded_suffix(audio_path)}"
            if audio_path.suffix.lower() == ".aac":
                embedded = scratch_dir / f"{audio_path.stem}_with_art.m4a"

            if self.single_file:
                # Render into a private scratch directory first so a same-named image
                # beside the source can never be overwritten by a single-file run.
                final_image = output_dir / f"{audio_path.stem}_with_art{suffix}"
                final_embedded = output_dir / f"{audio_path.stem}_with_art{embedded.suffix}"
                if image_path.is_file():
                    image_path.replace(final_image)
                    image_path = final_image
                # Do not fall back to a pre-existing image when the current render
                # intentionally removed its standalone image (keep-images unchecked).
                # This avoids making an old image appear to have survived this run.
                if embedded.is_file():
                    embedded.replace(final_embedded)
                    embedded = final_embedded
                else:
                    embedded = final_embedded if final_embedded.is_file() else embedded
                if audio_path.suffix.lower() == ".wav" and not getattr(settings, "generate_image_only", False):
                    wav_copy = output_dir / f"{audio_path.stem}_with_art.wav"
                    shutil.copy2(audio_path, wav_copy)
                    embedded = wav_copy
                shutil.rmtree(scratch_dir, ignore_errors=True)
            else:
                # Bulk output is isolated in a generated folder: retain source stems.
                bulk_embedded = output_dir / f"{self.output_stem or audio_path.stem}{embedded.suffix}"
                if embedded.is_file() and embedded != bulk_embedded:
                    embedded.replace(bulk_embedded)
                    embedded = bulk_embedded

            if embedded.is_file():
                output = embedded
                message = "Original renderer completed; artwork embedding output created."
            elif image_path.is_file():
                output = image_path
                message = "Original renderer completed; standalone waveform image created."
            else:
                if self.single_file:
                    shutil.rmtree(scratch_dir, ignore_errors=True)
                return ProcessingResult(audio_path, None, False, "Original renderer did not create an output file; see processing log.")
            if self.single_file:
                shutil.rmtree(scratch_dir, ignore_errors=True)
            return ProcessingResult(audio_path, output, True, message)
        finally:
            if self.single_file:
                shutil.rmtree(scratch_dir, ignore_errors=True)



    def render_waveform_preview(self, audio_path: str | Path, output_dir: str | Path, output_image_path: str | Path):
        """Render one preview through the original engine's drawing pipeline only."""
        audio_path, output_dir, output_image_path = Path(audio_path), Path(output_dir), Path(output_image_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        params = replace(self.params, keep_standalone_image=True)
        cmap = LinearSegmentedColormap.from_list("user_grad", list(params.color_nodes))
        try:
            success = _core().execute_single_waveform_render(
                self, str(audio_path), str(output_dir), cmap, params,
                preview_only=True,
                render_size=(int(self.settings.width), int(self.settings.height)),
                output_image_path=str(output_image_path),
            )
            return bool(success and output_image_path.is_file() and output_image_path.stat().st_size > 0)
        finally:
            from matplotlib import pyplot as plt
            plt.close("all")

    def render_circular_preview(self, audio_path: str | Path, output_dir: str | Path, mode: str, render_size: int, output_image_path: str | Path):
        """Render a circular preview through the original engine's preview-only branch."""
        from .models import ProcessingResult
        audio_path, output_dir, output_image_path = Path(audio_path), Path(output_dir), Path(output_image_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        params = RenderParams.from_settings(self.settings, preview=True, circular_mode=mode)
        try:
            success = _core().execute_single_circular_waveform(
                self, str(audio_path), str(output_dir),
                LinearSegmentedColormap.from_list("user_grad", list(params.color_nodes)), params,
                mode=mode, render_size=int(render_size), output_image_path=str(output_image_path),
                preview_only=True,
            )
            if success and output_image_path.is_file() and output_image_path.stat().st_size > 0:
                return ProcessingResult(audio_path, output_image_path, True, "Original engine preview generated.")
            return ProcessingResult(audio_path, None, False, "Original engine did not create a preview image.")
        except Exception as exc:
            return ProcessingResult(audio_path, None, False, str(exc))
        finally:
            from matplotlib import pyplot as plt
            plt.close("all")

    def render_circular(self, audio_path: str | Path, output_dir: str | Path, mode: str):
        from matplotlib import pyplot as plt
        from .models import ProcessingResult
        audio_path, output_dir = Path(audio_path), Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        params = self.params.with_circular_mode(mode)
        self._batch_circular_mode = mode
        scratch_dir = Path(tempfile.mkdtemp(prefix=".swarm_single_", dir=output_dir)) if self.single_file else output_dir
        try:
            try:
                _core().execute_single_circular_waveform(
                    self, str(audio_path), str(scratch_dir), None, params, mode=mode
                )
            except Exception as exc:
                if self.single_file:
                    shutil.rmtree(scratch_dir, ignore_errors=True)
                return ProcessingResult(audio_path, None, False, str(exc))
            finally:
                plt.close("all")
            # All circular modes use the same output-image suffix. Rendering mode
            # is independent of the filename.
            suffix_name = "with_art"
            suffix = "." + image_extension(getattr(self.settings, "output_format", "PNG"))
            image_path = scratch_dir / f"{audio_path.stem}_{suffix_name}{suffix}"
            embedded = scratch_dir / f"{audio_path.stem}_with_art{_embedded_suffix(audio_path)}"
            if audio_path.suffix.lower() == ".aac":
                embedded = scratch_dir / f"{audio_path.stem}_with_art.m4a"

            if self.single_file:
                final_image = output_dir / f"{audio_path.stem}_{suffix_name}{suffix}"
                final_embedded = output_dir / f"{audio_path.stem}_with_art{embedded.suffix}"
                if image_path.is_file():
                    image_path.replace(final_image)
                    image_path = final_image
                else:
                    image_path = final_image if final_image.is_file() else image_path
                if embedded.is_file():
                    embedded.replace(final_embedded)
                    embedded = final_embedded
                else:
                    embedded = final_embedded if final_embedded.is_file() else embedded
                if audio_path.suffix.lower() == ".wav" and not getattr(self.settings, "generate_image_only", False):
                    wav_copy = output_dir / f"{audio_path.stem}_with_art.wav"
                    shutil.copy2(audio_path, wav_copy)
                    embedded = wav_copy
                shutil.rmtree(scratch_dir, ignore_errors=True)
            else:
                bulk_image = output_dir / f"{audio_path.stem}{suffix}"
                if image_path.is_file() and image_path != bulk_image:
                    image_path.replace(bulk_image)
                    image_path = bulk_image
                bulk_embedded = output_dir / f"{self.output_stem or audio_path.stem}{embedded.suffix}"
                if embedded.is_file() and embedded != bulk_embedded:
                    embedded.replace(bulk_embedded)
                    embedded = bulk_embedded

            if embedded.is_file():
                result = ProcessingResult(audio_path, embedded, True, "Original circular renderer completed and artwork was embedded.")
            elif image_path.is_file():
                result = ProcessingResult(audio_path, image_path, True, "Original circular renderer completed.")
            else:
                result = ProcessingResult(audio_path, None, False, "Original circular renderer did not create an output file; see processing log.")
            if self.single_file:
                shutil.rmtree(scratch_dir, ignore_errors=True)
            return result
        finally:
            if self.single_file:
                shutil.rmtree(scratch_dir, ignore_errors=True)


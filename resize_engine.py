from PIL import Image
from pathlib import Path
import piexif


class ResizeConfig:
    def __init__(
        self,
        input_dir: Path,
        output_dir: Path,
        max_edge: int,
        max_kb: int,
        start_quality: int = 88,
        min_quality: int = 65,
        quality_step: int = 3,
        copyright_text: str = "",
        artist: str = "",
    ):
        self.input_dir = input_dir
        self.output_dir = output_dir
        self.max_edge = max_edge
        self.max_kb = max_kb
        self.start_quality = start_quality
        self.min_quality = min_quality
        self.quality_step = quality_step
        self.copyright_text = copyright_text
        self.artist = artist


def run_resize(cfg: ResizeConfig, log):
    cfg.output_dir.mkdir(parents=True, exist_ok=True)

    if cfg.copyright_text or cfg.artist:
        parts = []
        if cfg.copyright_text:
            parts.append(f"Copyright='{cfg.copyright_text}'")
        if cfg.artist:
            parts.append(f"Artist='{cfg.artist}'")
        log("EXIF metadata will be written: " + ", ".join(parts))
    else:
        log("No EXIF metadata will be written")
        
    for img_path in cfg.input_dir.glob("*.*"):
        try:
            img = Image.open(img_path).convert("RGB")
            w, h = img.size

            scale = cfg.max_edge / max(w, h)
            if scale < 1:
                img = img.resize(
                    (int(w * scale), int(h * scale)),
                    Image.LANCZOS
                )

            exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}, "thumbnail": None}

            if cfg.copyright_text:
                exif_dict["0th"][piexif.ImageIFD.Copyright] = cfg.copyright_text.encode("utf-8")

            if cfg.artist:
                exif_dict["0th"][piexif.ImageIFD.Artist] = cfg.artist.encode("utf-8")

            exif_bytes = piexif.dump(exif_dict)

            out_path = cfg.output_dir / img_path.with_suffix(".jpg").name

            quality = cfg.start_quality
            while True:
                img.save(
                    out_path,
                    format="JPEG",
                    quality=quality,
                    optimize=True,
                    progressive=True,
                    exif=exif_bytes
                )

                size_kb = out_path.stat().st_size / 1024

                if size_kb <= cfg.max_kb:
                    break

                if quality <= cfg.min_quality:
                    log(f"WARNING: {out_path.name} hit min quality ({size_kb:.0f} KB)")
                    break

                quality -= cfg.quality_step

            log(f"{out_path.name}: {size_kb:.0f} KB (q={quality})")

        except Exception as e:
            log(f"Skipped {img_path.name}: {e}")

    log("Completed")
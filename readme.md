# WebPrepImage

WebPrepImage is a small Windows utility for preparing large images for the web by
constraining both pixel dimensions and file size in a predictable way.

It is designed for photographers and developers who already have images and
simply need web-ready versions without uploading files or dealing with complex
image software.

---

## Why this exists

WebPrepImage was built to remove guesswork from web image preparation. It enforces 
both pixel dimensions and file size limits in one predictable pass, without 
uploading files or relying on presets.

## What it does

- Batch processes images from a selected input folder
- Resizes images by **maximum long edge**
- Ensures output stays under a **target file size (KB)**
- Starts at maximum JPEG quality and reduces quality **only if required**
- Outputs JPEG files
- Optionally writes minimal EXIF metadata (copyright / artist)
- Runs entirely locally

---

## What it does NOT do

- RAW file development
- Color correction or editing
- Image previews
- Cloud uploads
- Asset management
- Metadata stripping beyond what is explicitly written

This is a focused utility, not a photo editor.

---

## Supported input formats

WebPrepImage supports common image formats that Pillow (PIL) can open, including:

- JPEG / JPG
- PNG
- TIFF
- BMP
- Other standard raster formats supported by Pillow

RAW camera formats such as CR2, NEF, ARW, RAF, DNG, etc. are **not supported** and
will be skipped during processing.

---

## Usage

1. Download **WebPrepImage.exe** from the GitHub Releases page
2. Launch the application
3. Select an input directory containing images
4. Select an output directory
5. Set:
   - Maximum long edge (pixels)
   - Maximum file size (KB)
   - JPEG quality limits (optional)
6. Click **Go**

Progress and results are shown in the log window.  
When processing finishes, the log will display **Completed**.

---

## EXIF metadata

Copyright and artist fields are optional.

- If left empty, no EXIF metadata is written
- If provided, the application will log exactly what metadata is added

No metadata is written silently.

---

## Platform

- Windows (standalone EXE)
- No Python installation required

---

## License

MIT License

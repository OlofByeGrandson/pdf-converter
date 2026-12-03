<p align="center">
  <img src="icon.png" width="128" alt="PDF Converter icon">
</p>

<h1 align="center">PDF ⇄ JPG Converter</h1>

<p align="center">A simple Windows desktop app that converts PDF pages to JPG images and merges images into a single PDF.</p>

## Features

- **PDF → JPG** every page is saved as a separate JPG in a folder next to the PDF (`MY_FILE_imgs/page_1.jpg`, …)
- **Images → PDF** merge JPG, PNG, BMP, TIFF or WEBP files into one PDF (selection order = page order)
- Mode chosen from a drop-down list, files picked with a standard file dialog

## Download

A ready-to-run `.exe` is available on the [Releases](../../releases) page, so no Python installation needed.

## Requirements

**Poppler** is required for the *PDF → JPG* mode (the *Images → PDF* mode works without it):

1. Download the latest `Release-xx.xx.x-0.zip` from [poppler-windows releases](https://github.com/oschwartz10612/poppler-windows/releases).
2. Unzip it, e.g. to `C:\poppler`.
3. Add the `Library\bin` folder to your `PATH` environment variable
   (or set `POPPLER_PATH` at the top of `pdf_converter.py`).


The executable will be created in the `dist` folder.

## License

[MIT](LICENSE)

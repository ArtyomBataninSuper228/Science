import sys
from pathlib import Path
import fitz  # PyMuPDF
from PIL import Image, ImageEnhance

def convert_to_1bit_tiff(input_path: str, dpi: int = 600, contrast: float = 1.15, k = 2):
    path = Path(input_path)
    out_dir = path.parent / f"{path.stem}_print600"
    out_dir.mkdir(exist_ok=True)

    images = []

    if path.suffix.lower() == ".pdf":
        doc = fitz.open(path)
        for page in doc:
            # Рендерим сразу в Grayscale (csGRAY) на нужном DPI
            pix = page.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
            img = Image.frombytes("L", [pix.width, pix.height], pix.samples)
            images.append(img)
    else:
        img = Image.open(path).convert("L")
        images.append(img)

    for i, img in enumerate(images, start=1):
        # Слегка поднимаем контраст, чтобы на бумаге картинка не выглядела бледной
        if contrast != 1.0:
            img = ImageEnhance.Contrast(img).enhance(contrast)
            img = img.resize((img.size[0]*k, img.size[1]*k))

        # Дизеринг Флойда-Стейнберга в честный 1-битный ч/б (mode '1')
        bw_img = img.convert("1", dither=Image.Dither.FLOYDSTEINBERG)

        out_file = out_dir / f"page_{i:03d}.tif"
        bw_img.save(
            out_file,
            format="TIFF",
            compression="group4",
            dpi=(dpi, dpi)
        )
        print(f"Сохранено: {out_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python dither_print.py file.pdf")
    else:
        #f = "Labs/7/1/G.png"
        convert_to_1bit_tiff(sys.argv[1], dpi = 600, k = 4)

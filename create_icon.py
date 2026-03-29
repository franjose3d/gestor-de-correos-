"""Genera icon.ico y logo.png desde el logo de MMDevs"""
import sys
import subprocess
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Instalando Pillow...")
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pillow'])
    from PIL import Image, ImageDraw


def remove_background(img, thresh=35):
    """
    Elimina el fondo exterior haciendo flood fill desde las 4 esquinas.
    El interior del hexagono (aunque sea oscuro) queda intacto.
    """
    work = img.convert('RGB')
    w, h = work.size
    sentinel = (255, 0, 255)  # magenta como marcador temporal

    for corner in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        ImageDraw.floodfill(work, corner, sentinel, thresh=thresh)

    rgba = img.convert('RGBA')
    work_px = work.load()
    rgba_px = rgba.load()

    for y in range(h):
        for x in range(w):
            if work_px[x, y] == sentinel:
                rgba_px[x, y] = (0, 0, 0, 0)  # fondo → transparente

    return rgba


def snap_alpha(img):
    """
    Fuerza el canal alpha a ser binario (0 o 255).
    Elimina los bordes difuminados causados por artefactos JPEG.
    """
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            px[x, y] = (r, g, b, 255 if a >= 128 else 0)
    return img


def create_assets():
    logo_path = Path(r"C:\Users\Pc\Desktop\Mmdev\logoMmdevs.jpeg")
    if not logo_path.exists():
        logo_path = Path("logoMmdevs.jpeg")
    if not logo_path.exists():
        print("ERROR: No se encontro logoMmdevs.jpeg")
        return

    img = Image.open(logo_path).convert('RGBA')
    w, h = img.size
    print(f"Logo cargado: {w}x{h}")

    # 1. icon.ico — logo completo (fondo oscuro queda bien como icono de escritorio)
    img.save('icon.ico', sizes=[(16,16), (32,32), (48,48), (64,64), (128,128), (256,256)])
    print("icon.ico generado")

    # 2. logo.png para la app:
    #    - Recortar solo el hexagono (top 68%, sin el texto "MM DEVS")
    #    - Eliminar fondo exterior
    #    - Bordes binarios para nitidez
    #    - Redimensionar a 64x64
    print("Generando logo.png...")

    hex_only = img.crop((0, 0, w, int(h * 0.68)))          # solo el hexagono
    work = hex_only.resize((512, 512), Image.LANCZOS)       # tamaño de trabajo rapido
    clean = remove_background(work, thresh=35)               # eliminar fondo
    crisp = snap_alpha(clean)                                # bordes nitidos
    logo_final = crisp.resize((64, 64), Image.LANCZOS)      # tamaño final
    logo_final.save('logo.png')
    print("logo.png generado (64x64, hexagono, fondo transparente, bordes nitidos)")


if __name__ == "__main__":
    create_assets()

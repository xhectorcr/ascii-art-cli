import argparse
from PIL import Image

CHARS = "@%#*+=-:. "

def rgb_to_ansi(r, g, b, char):
    return f"\033[38;2;{r};{g};{b}m{char}\033[0m"

def image_to_ascii(path, width=80, color=False, save=False):
    img = Image.open(path)
    w, h = img.size
    aspect = h / w
    new_h = max(1, int(width * aspect * 0.45))  # nunca cero
    img = img.resize((width, new_h))

    if not color:
        img = img.convert("L")
        pixels = img.getdata()
        mapped = [
            CHARS[p * (len(CHARS) - 1) // 255] for p in pixels
        ]
    else:
        img = img.convert("RGB")
        pixels = list(img.getdata())
        mapped = [
            rgb_to_ansi(
                r, g, b,
                CHARS[((r + g + b) // 3) * (len(CHARS) - 1) // 255]
            )
            for r, g, b in pixels
        ]

    lines = [
        "".join(mapped[i:i+width])
        for i in range(0, len(mapped), width)
    ]
    output = "\n".join(lines)

    if save:
        with open("logo.txt", "w", encoding="utf-8") as f:
            f.write(output)

    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convertir imagen a ASCII")
    parser.add_argument("imagen", help="Ruta de la imagen")
    parser.add_argument("--width", type=int, default=80, help="Ancho en caracteres")
    parser.add_argument("--color", action="store_true", help="Salida a color")
    parser.add_argument("--save", action="store_true", help="Guardar en logo.txt")
    args = parser.parse_args()

    result = image_to_ascii(args.imagen, args.width, args.color, args.save)
    print(result)

"""Hoja de contacto: python3 ver.py salida.png zoom columnas archivo.png[:fila] ... (usa el manifiesto para el tamaño)"""
import sys, json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../assets/')
def hoja(sal, z, cols, imgs, fondo=(58, 74, 66, 255)):
    fs = []; x = y = m = 0; W = cols
    for im in imgs:
        if x + im.width > W: x = 0; y += m; m = 0
        fs.append((im, x, y)); x += im.width; m = max(m, im.height)
    b = Image.new('RGBA', (W, y + m), fondo)
    for im, a, c in fs: b.alpha_composite(im, (a, c))
    b.resize((b.width * z, b.height * z), 0).save(sal)
if __name__ == '__main__':
    M = json.load(open(D + 'manifest.json')); ims = []
    for a in sys.argv[4:]:
        cat, id = a.split('/')[:2]; e = M[cat][id]; im = Image.open(D + e['file']).convert('RGBA')
        nf = len(e.get('anims', {})) or 1; ims.append(im.crop((0, 0, im.width, e['fh'] * nf)))
    hoja(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), ims)

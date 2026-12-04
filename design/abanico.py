# -*- coding: utf-8 -*-
"""Abanico de pétalos para imprimir en 3D: impresos/abanico-3d/.

    pip install shapely trimesh mapbox_earcut manifold3d matplotlib
    python3 design/abanico.py impresos/abanico-3d [escala]

Sale de dos referencias: los pétalos de línea fina de las tarjetas de
servilleta (cada lóbulo es un pétalo, con su raya dorada en el contorno) y el
abanico de encaje de bolillos (todo calado, con el borde hecho de un hilo más
grueso). Aquí el «hilo» es el marco y las costillas que quedan en relieve, y
el encaje son las ranuras radiales que dejan pasar la luz.

Una sola pieza plana, sin soportes:

    placa 2 mm  ·  relieve (marco, costillas, monograma) +1 mm = 3 mm en total
    ancho 187 mm, alto 183 mm  →  cabe en una cama de 220 x 220

Si la cama es más chica, el tercer argumento escala todo (0.8 → 150 mm de ancho).
Las ranuras (2.2 mm) y los puentes entre ellas (≥2.5 mm) están medidos antes de
escalar: a 0.8 los puentes quedan en 2 mm, que es lo mínimo que yo bajaría.
"""
import math, os, sys
import numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
import trimesh

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "..", "assets", "fonts", "noiretblanc.otf")

# --- medidas (mm, antes de escalar) -----------------------------------------
ABRE = 110.0            # grados que abre el abanico
LOBULOS = 5             # pétalos
R_BASE, R_ALTO = 108.0, 17.0   # el contorno va de 108 a 125 mm del pivote
R_INT = 30.0            # donde empieza la hoja (abajo de ahí es el mango)
MARCO = 3.2             # grosor del marco en relieve
COSTILLA = 3.0          # costilla entre pétalos
RANURA = 2.2            # ancho de cada ranura
PLACA, RELIEVE = 2.0, 1.0
MANGO_LARGO = 55.0
MANGO_ANCHO = (16.0, 22.0)     # junto al pivote, y en la punta
OJAL = 8.0              # agujero para el listón


def contorno(a):
    """Radio del borde a un ángulo: cada lóbulo es una media luna redonda."""
    a0 = 90 - ABRE / 2
    u = ((a - a0) / (ABRE / LOBULOS)) % 1.0
    if a >= a0 + ABRE - 1e-9:
        u = 1.0
    return R_BASE + R_ALTO * math.sin(math.pi * u) ** 0.55


def polar(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def hoja():
    a0, a1 = 90 - ABRE / 2, 90 + ABRE / 2
    ang = np.linspace(a0, a1, 900)
    ext = [polar(contorno(a), a) for a in ang]
    inte = [polar(R_INT, a) for a in ang[::-1]]
    return Polygon(ext + inte)


def mango():
    w0, w1 = MANGO_ANCHO
    p = Polygon([(-w0 / 2, 26), (w0 / 2, 26), (w1 / 2, -MANGO_LARGO + 8),
                 (-w1 / 2, -MANGO_LARGO + 8)])
    punta = Point(0, -MANGO_LARGO + 8).buffer(w1 / 2, 64)
    return unary_union([p, punta])


def silueta():
    s = unary_union([hoja(), mango()])
    s = s.buffer(4, 32).buffer(-4, 32)          # redondea las esquinas internas
    s = s.buffer(-1, 32).buffer(1, 32)
    ojal = Point(0, -MANGO_LARGO + 8).buffer(OJAL / 2, 48)
    return s.difference(ojal)


def ranuras():
    a0 = 90 - ABRE / 2
    paso = ABRE / LOBULOS
    cortes = []
    for l in range(LOBULOS):
        # largas: 5 por pétalo, desde el collar hasta casi el borde
        for k in range(5):
            a = a0 + paso * (l + (k + 0.5) / 5)
            fin = contorno(a) - MARCO - 2.0
            cortes.append(LineString([polar(68, a), polar(fin, a)]).buffer(RANURA / 2, 24))
        # cortas: en medio de las largas, nacen más afuera donde hay espacio
        for k in range(1, 5):
            a = a0 + paso * (l + k / 5)
            fin = contorno(a) - MARCO - 2.0
            cortes.append(LineString([polar(96, a), polar(fin, a)]).buffer(RANURA / 2, 24))
    return unary_union(cortes)


def monograma():
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), "J & M", size=30, prop=FontProperties(fname=FUENTE))
    polys = [Polygon(p) for p in tp.to_polygons() if len(p) > 3]
    forma = None
    for p in sorted(polys, key=lambda q: -q.area):   # par-impar: los huecos de J, M, &
        if not p.is_valid:
            p = p.buffer(0)
        forma = p if forma is None else forma.symmetric_difference(p)
    forma = forma.buffer(0.5, 16)                    # un trazo fino no imprime: engrosa
    x0, y0, x1, y1 = forma.bounds
    forma = affinity.translate(forma, -(x0 + x1) / 2, -(y0 + y1) / 2)
    k = min(50.0 / (forma.bounds[2] - forma.bounds[0]), 13.0 / (forma.bounds[3] - forma.bounds[1]) * 1.6)
    forma = affinity.scale(forma, k, k, origin=(0, 0))      # cabe en 50 mm de ancho
    return affinity.translate(forma, 0, 44)


def extruir(geom, alto, z0=0.0):
    piezas = []
    for p in (geom.geoms if isinstance(geom, MultiPolygon) else [geom]):
        if p.is_empty or p.area < 0.05:
            continue
        m = trimesh.creation.extrude_polygon(p, alto)
        m.apply_translation([0, 0, z0])
        piezas.append(m)
    return trimesh.util.concatenate(piezas)


def construye():
    sil = silueta()
    placa = sil.difference(ranuras())

    a0 = 90 - ABRE / 2
    paso = ABRE / LOBULOS
    costillas = []
    for l in range(LOBULOS + 1):
        a = a0 + paso * l
        costillas.append(LineString([polar(63, a), polar(contorno(a) + 2, a)])
                         .buffer(COSTILLA / 2, cap_style="flat"))
    # collar: un arco que amarra las ranuras largas y enmarca el monograma
    ar = np.linspace(a0, a0 + ABRE, 300)
    collar = LineString([polar(63, a) for a in ar]).buffer(2.0, cap_style="flat")
    marco = sil.difference(sil.buffer(-MARCO, 32))
    # el borde del mango y del ojal también lleva marco (sil ya trae el ojal)
    relieve = unary_union([marco, *costillas, collar, monograma()]).intersection(placa)

    placa = placa.buffer(0).simplify(0.01)
    relieve = relieve.buffer(0).simplify(0.01)
    base = extruir(placa, PLACA)
    alto = extruir(relieve, PLACA + RELIEVE)
    for m in (base, alto):
        m.merge_vertices()
        trimesh.repair.fix_normals(m)
        trimesh.repair.fill_holes(m)
    malla = trimesh.boolean.union([base, alto], engine="manifold", check_volume=False)
    return malla, placa, relieve


def vista(placa, relieve, ruta):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 7), dpi=200)
    fig.patch.set_facecolor("#f1ece3")
    ax.set_facecolor("#f1ece3")

    from matplotlib.path import Path
    from matplotlib.patches import PathPatch

    def pinta(g, color):
        for p in (g.geoms if isinstance(g, MultiPolygon) else [g]):
            if p.is_empty:
                continue
            anillos = [p.exterior] + list(p.interiors)
            v = np.concatenate([np.asarray(r.coords) for r in anillos])
            c = np.concatenate([[Path.MOVETO] + [Path.LINETO] * (len(r.coords) - 2) + [Path.CLOSEPOLY]
                                for r in anillos])
            ax.add_patch(PathPatch(Path(v, c), fc=color, ec="none"))
    pinta(placa, "#d8c9a6")
    pinta(relieve, "#8a6a2f")
    ax.autoscale_view()
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(ruta, bbox_inches="tight", facecolor=fig.get_facecolor())


if __name__ == "__main__":
    salida = sys.argv[1] if len(sys.argv) > 1 else "impresos/abanico-3d"
    escala = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    os.makedirs(salida, exist_ok=True)
    malla, placa, relieve = construye()
    if escala != 1.0:
        malla.apply_scale(escala)
    malla.export(os.path.join(salida, "abanico-petalos.stl"))
    vista(placa, relieve, os.path.join(salida, "abanico-petalos.png"))
    x, y, z = malla.extents
    print("watertight:", malla.is_watertight, "· volumen %.1f cm³" % (malla.volume / 1000))
    print("medidas: %.0f x %.0f x %.1f mm" % (x, y, z))

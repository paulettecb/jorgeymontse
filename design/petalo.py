# -*- coding: utf-8 -*-
"""Porta-servilleta de pétalo, para imprimir en 3D: impresos/petalo-3d/.

    pip install shapely trimesh mapbox_earcut manifold3d matplotlib
    python3 design/petalo.py impresos/petalo-3d

Tres piezas, como las tarjetas de referencia (pétalo de líneas finas, filete
dorado en el contorno y aro de madera):

  petalo.stl   placa 2.4 mm con las venas grabadas (0.8 de ancho, 0.8 de
               hondo), el monograma grabado, el canal del filete y el
               agujero donde entra el aro. Imprimir en crema.
  filete.stl   el contorno y las divisiones entre pétalos, 1.2 x 0.8 mm,
               una sola pieza. Imprimir en dorado y pegar en el canal.
  aro.stl      aro de 64 mm con espiga que entra en el petalo (impreso
               boca abajo para no necesitar soportes). Imprimir en café.

La servilleta pasa por el aro: 42 mm libres.
"""
import math, os, sys
import numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
import trimesh

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "..", "assets", "fonts", "noiretblanc.otf")

LIMITES = [4.0, 34.0, 68.0, 112.0, 146.0, 176.0]     # 5 pétalos, 172° en total
PICOS = [90, 100, 112, 100, 90]
VALLE = 72.0
HUB = 30.5                      # disco detrás del aro (el aro mide 32 de radio)
HUECO = 27.3                    # agujero donde entra la espiga (r 27.0 + holgura)
ESPESOR, PROF = 2.4, 0.8
VENA, PASO_VENA = 0.8, 1.9      # ancho de la vena y grados entre venas
CANAL, FILETE = 1.4, 1.2
ARO_INT, ARO_EXT, ARO_ALTO = 21.0, 32.0, 12.0
ESPIGA, ESPIGA_ALTO = 27.0, 2.4


def polar(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def lobulo(a):
    for i in range(5):
        if LIMITES[i] <= a <= LIMITES[i + 1]:
            return i
    return 0 if a < LIMITES[0] else 4


def contorno(a):
    i = lobulo(a)
    u = min(max((a - LIMITES[i]) / (LIMITES[i + 1] - LIMITES[i]), 0), 1)
    return VALLE + (PICOS[i] - VALLE) * math.sin(math.pi * u) ** 0.55


def silueta():
    ang = np.linspace(LIMITES[0], LIMITES[-1], 1200)
    ext = [polar(contorno(a), a) for a in ang]
    ent = [polar(24, a) for a in ang[::-1]]
    s = unary_union([Polygon(ext + ent), Point(0, 0).buffer(HUB, 96)])
    return s.buffer(3, 32).buffer(-3, 32).buffer(-1, 32).buffer(1, 32)


def venas(prohibido):
    cortes = []
    for i in range(5):
        a0, a1 = LIMITES[i] + 1.6, LIMITES[i + 1] - 1.6
        c = (LIMITES[i] + LIMITES[i + 1]) / 2
        n = int((a1 - a0) / PASO_VENA)
        for k in range(n + 1):
            a = a0 + (a1 - a0) * k / n
            pts = []
            for t in np.linspace(0, 1, 40):
                aa = a + (c - a) * 0.22 * t * t     # las venas se cierran hacia el centro del pétalo
                r = 36 + (contorno(a) - 3.4 - 36) * t
                pts.append(polar(r, aa))
            cortes.append(LineString(pts).buffer(VENA / 2, 8))
    return unary_union(cortes).difference(prohibido)


def filete(sil):
    adentro = sil.buffer(-1.6)
    anillo = adentro.difference(sil.buffer(-1.6 - FILETE))
    div = []
    for b in LIMITES[1:-1]:
        div.append(LineString([polar(36, b), polar(VALLE - 0.5, b)]).buffer(FILETE / 2, cap_style="flat"))
    f = unary_union([anillo, *div]).intersection(adentro.buffer(0.01))
    return f.difference(Point(0, 0).buffer(36))


def monograma():
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), "J & M", size=20, prop=FontProperties(fname=FUENTE))
    polys = [Polygon(p).buffer(0) for p in tp.to_polygons() if len(p) > 3]
    forma = None
    for p in sorted(polys, key=lambda q: -q.area):
        forma = p if forma is None else forma.symmetric_difference(p)
    forma = forma.buffer(0.3, 16)
    x0, y0, x1, y1 = forma.bounds
    forma = affinity.translate(forma, -(x0 + x1) / 2, -(y0 + y1) / 2)
    k = 26.0 / (forma.bounds[2] - forma.bounds[0])
    return affinity.translate(affinity.scale(forma, k, k, origin=(0, 0)), 0, 47)


def extruir(geom, alto, z0=0.0):
    piezas = []
    for p in (geom.geoms if isinstance(geom, MultiPolygon) else [geom]):
        if p.is_empty or p.area < 0.02:
            continue
        m = trimesh.creation.extrude_polygon(p, alto)
        m.apply_translation([0, 0, z0])
        piezas.append(m)
    return trimesh.util.concatenate(piezas)


def limpia(m):
    m.merge_vertices()
    trimesh.repair.fix_normals(m)
    trimesh.repair.fill_holes(m)
    return m


def petalo():
    sil = silueta()
    f = filete(sil)
    canal = f.buffer(0.2)
    texto = monograma()
    sin_hueco = sil.difference(Point(0, 0).buffer(HUECO, 96))
    graba = unary_union([venas(texto.buffer(2.0).union(canal.buffer(0.8))), canal, texto])
    capa_alta = sin_hueco.difference(graba).buffer(0).simplify(0.01)
    base = extruir(sin_hueco.buffer(0).simplify(0.01), ESPESOR - PROF)
    alta = extruir(capa_alta, PROF, ESPESOR - PROF)
    m = trimesh.boolean.union([limpia(base), limpia(alta)], engine="manifold", check_volume=False)
    return m, sil, f, graba


def aro():
    r_i, r_e, h = ARO_INT, ARO_EXT, ARO_ALTO
    b = 1.2
    perfil = [(r_i, 0), (r_e - b, 0), (r_e, b), (r_e, h - b), (r_e - b, h),
              (ESPIGA, h), (ESPIGA, h + ESPIGA_ALTO), (r_i, h + ESPIGA_ALTO), (r_i, 0)]
    m = trimesh.creation.revolve(np.array(perfil), sections=180)
    return m


def vista(sil, f, graba, ruta):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch, Circle
    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=200)
    fig.patch.set_facecolor("#cfc7bc")
    ax.set_facecolor("#cfc7bc")

    def pinta(g, color, z):
        for p in (g.geoms if isinstance(g, MultiPolygon) else [g]):
            if p.is_empty:
                continue
            an = [p.exterior] + list(p.interiors)
            v = np.concatenate([np.asarray(r.coords) for r in an])
            c = np.concatenate([[Path.MOVETO] + [Path.LINETO] * (len(r.coords) - 2) + [Path.CLOSEPOLY] for r in an])
            ax.add_patch(PathPatch(Path(v, c), fc=color, ec="none", zorder=z))
    pinta(sil, "#f3ecdd", 1)
    pinta(graba.difference(f.buffer(0.2)), "#c9b88e", 2)
    pinta(f, "#c9a24b", 3)
    ax.add_patch(Circle((0, 0), ARO_EXT, fc="#7a4a2b", ec="none", zorder=4))
    ax.add_patch(Circle((0, 0), ARO_INT, fc="#cfc7bc", ec="none", zorder=5))
    ax.autoscale_view()
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(ruta, bbox_inches="tight", facecolor=fig.get_facecolor())


if __name__ == "__main__":
    salida = sys.argv[1] if len(sys.argv) > 1 else "impresos/petalo-3d"
    os.makedirs(salida, exist_ok=True)
    mp, sil, f, graba = petalo()
    mf = limpia(extruir(f, PROF))
    ma = aro()
    for nombre, m in (("petalo", mp), ("filete", mf), ("aro", ma)):
        m.export(os.path.join(salida, nombre + ".stl"))
        x, y, z = m.extents
        print("%-7s %5.0f x %4.0f x %4.1f mm · cerrada: %s" % (nombre, x, y, z, m.is_watertight))
    vista(sil, f, graba, os.path.join(salida, "petalo-vista.png"))

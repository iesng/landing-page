"""Exportiert die Spot-Illustrationen als EPS (Vektor, CMYK-fähig für Druck/Film).

Aufruf: python3 export_eps.py   (benötigt: pip install cairosvg)
- spots/*.svg       -> eps/spots/*.eps       (1 px = 1 pt, Hellmodus, BoundingBox eng ums Motiv)
- film/svg/*.svg    -> eps/film/*.eps        (1920 x 1080 pt)
Darkmode-Regeln (@media) werden entfernt, da EPS keine Medienabfragen kennt.
"""
import os, re, glob, shutil
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))


def strip_media(svg):
    out, i = [], 0
    while (j := svg.find("@media", i)) != -1:
        out.append(svg[i:j])
        k, depth = svg.index("{", j), 0
        while True:
            depth += {"{": 1, "}": -1}.get(svg[k], 0)
            k += 1
            if depth == 0:
                break
        i = k
    out.append(svg[i:])
    return "".join(out)


def export(src_glob, dst_dir):
    shutil.rmtree(dst_dir, ignore_errors=True)
    os.makedirs(dst_dir)
    n = 0
    for f in sorted(glob.glob(src_glob)):
        svg = strip_media(open(f, encoding="utf-8").read())
        cairosvg.svg2eps(bytestring=svg.encode("utf-8"),
                         write_to=os.path.join(dst_dir, os.path.basename(f)[:-4] + ".eps"), dpi=72)
        n += 1
    return n


if __name__ == "__main__":
    a = export(os.path.join(HERE, "spots", "*.svg"), os.path.join(HERE, "eps", "spots"))
    b = export(os.path.join(HERE, "film", "svg", "*.svg"), os.path.join(HERE, "eps", "film"))
    print(f"{a} Spot-EPS, {b} Film-EPS")

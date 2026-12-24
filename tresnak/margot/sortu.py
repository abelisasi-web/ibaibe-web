"""Eszenak webgunerako sortu / Genera las escenas para la web (src/_includes/margot/<id>.njk).
Erabilera / uso:  python3 tresnak/margot/sortu.py            -> todas
                  python3 tresnak/margot/sortu.py jaten,gosaria -> solo esas
"""
import sys, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
import eszenak
from mrig import scene

ids = sys.argv[1].split(",") if len(sys.argv) > 1 else list(eszenak.SC)
for i in ids:
    f, eu, es = eszenak.SC[i]
    P = "m" + i[:4]  # aurrizki bakarra orrian / prefijo único de ids en la página
    lab = "{{ '%s' if lang == 'eu' else '%s' }}" % (eu, es)
    (REPO / "src/_includes/margot" / f"{i}.njk").write_text(scene(f(P), P, lab) + "\n")
    print("ok", i)

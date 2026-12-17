import argparse, json, sys
from .core import chart_svg, demo_entities, explore
from .server import serve

TITLES = {"en": "ARA 1378 — Folklore Explorer (demo, 2026-12-17)",
          "pt": "ARA 1378 — Explorador de Folclore (demo, 2026-12-17)",
          "es": "ARA 1378 — Explorador de Folclore (demo, 2026-12-17)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for i in summary["items"]:
        print(f"- {i['name']:<16} curiosity {i['score']:>5.1f}  {i['status']:<9} {i['meta']}")
    for e in summary["edges"]:
        print(f"  {e['a']} — {e['b']}: {', '.join(e['shared'])}")
    print(f"{summary['count']} characters · {summary['connections']} connections · "
          f"mean curiosity {summary['mean_score']:.1f} · {summary['flagged']} isolated · hub {summary['top']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1378 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1378")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "explore", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(explore(demo_entities()), a.lang); return 0
        if a.cmd == "explore":
            if not a.arg:
                print("usage: ara1378 explore exemplo/dados.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(explore(data["entities"]), a.lang); return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, KeyError, OSError) as e:
        print(str(e), file=sys.stderr); return 1
    return 2

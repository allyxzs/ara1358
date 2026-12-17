"""CLI: demo, explore, grafico, serve, --version (--lang en|pt|es)."""
import json
import sys

from . import PORTA, __version__
from .core import DEMO_INPUT, explore, grafico_svg, report
from .server import serve

USAGE = """ARA 1358 — Craft Explorer

Usage:
  ara1358 demo [--lang en|pt|es]
  ara1358 explore <file.json>
  ara1358 grafico [output.svg]
  ara1358 serve        # http://127.0.0.1:13580
  ara1358 --version"""


def main(argv=None):
    raw = list(sys.argv[1:] if argv is None else argv)
    lang, args, i = "en", [], 0
    while i < len(raw):
        if raw[i] == "--lang" and i + 1 < len(raw):
            lang = raw[i + 1]
            i += 2
        else:
            args.append(raw[i])
            i += 1
    if lang not in ("en", "pt", "es"):
        print("--lang must be en, pt or es", file=sys.stderr)
        return 1
    cmd = args[0] if args else "help"
    try:
        if cmd in ("--version", "-V", "version"):
            print(f"ara1358 {__version__}")
        elif cmd == "demo":
            sys.stdout.write(report(explore(DEMO_INPUT), lang, demo=True))
        elif cmd == "explore":
            if len(args) < 2:
                print("usage: ara1358 explore <file.json>", file=sys.stderr)
                return 1
            with open(args[1], encoding="utf-8") as fh:
                data = json.load(fh)
            sys.stdout.write(report(explore(data), lang))
        elif cmd == "grafico":
            svg = grafico_svg(explore(DEMO_INPUT))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(svg)
                print(f"wrote {args[1]}")
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve()
        else:
            print(USAGE)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0

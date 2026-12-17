"""Connection graph over craft pieces: hubs, bridges, curiosities."""
from collections import Counter, defaultdict
from itertools import combinations

DEMO_INPUT = {
  "pieces": [
    {
      "name": "Panela de Barro Preto",
      "technique": "ceramics",
      "material": "clay",
      "region": "Southeast",
      "tags": [
        "fire",
        "kitchen",
        "signed"
      ]
    },
    {
      "name": "Rede de Renda de Bilro",
      "technique": "lace",
      "material": "cotton thread",
      "region": "Northeast",
      "tags": [
        "knots",
        "wedding",
        "signed"
      ]
    },
    {
      "name": "Cesto de Palha",
      "technique": "basketry",
      "material": "straw",
      "region": "North",
      "tags": [
        "knots",
        "river",
        "harvest"
      ]
    },
    {
      "name": "Viola de Cocho",
      "technique": "luthiery",
      "material": "wood",
      "region": "Midwest",
      "tags": [
        "music",
        "river",
        "signed"
      ]
    },
    {
      "name": "Manto de Penas",
      "technique": "featherwork",
      "material": "feathers",
      "region": "North",
      "tags": [
        "ceremony",
        "river",
        "rare"
      ]
    },
    {
      "name": "Azulejo Pintado",
      "technique": "ceramics",
      "material": "glazed clay",
      "region": "South",
      "tags": [
        "fire",
        "painting",
        "kitchen"
      ]
    },
    {
      "name": "Boneca de Pano",
      "technique": "dollmaking",
      "material": "fabric",
      "region": "Northeast",
      "tags": [
        "wedding",
        "painting",
        "childhood"
      ]
    },
    {
      "name": "Escultura em Pedra-Sabao",
      "technique": "stone carving",
      "material": "soapstone",
      "region": "Southeast",
      "tags": [
        "ceremony",
        "signed",
        "rare"
      ]
    }
  ]
}


def _piece_nodes(piece):
    nodes = []
    for category in ("technique", "material", "region"):
        label = str(piece.get(category) or "").strip()
        if label:
            nodes.append((category, label))
    for tag in piece.get("tags") or []:
        label = str(tag).strip()
        if label:
            nodes.append(("tag", label))
    # unique, order-stable
    seen, unique = set(), []
    for node in nodes:
        if node not in seen:
            seen.add(node)
            unique.append(node)
    return unique


def explore(data):
    """Build the co-occurrence graph. Two nodes connect when they share a piece."""
    if not isinstance(data, dict) or not isinstance(data.get("pieces"), list) or not data["pieces"]:
        raise ValueError('expected {"pieces":[...]} with at least one piece')
    neighbours = defaultdict(set)
    categories = {}
    edge_weights = Counter()
    for i, piece in enumerate(data["pieces"]):
        if not isinstance(piece, dict) or not str(piece.get("name") or "").strip():
            raise ValueError(f"piece {i + 1} needs a non-empty name")
        nodes = _piece_nodes(piece)
        if len(nodes) < 2:
            raise ValueError(f"piece {piece['name']!r} needs at least two of technique/material/region/tags")
        for category, label in nodes:
            categories[label] = category
            neighbours.setdefault(label, set())
        for a, b in combinations(sorted(label for _, label in nodes), 2):
            edge_weights[(a, b)] += 1
            neighbours[a].add(b)
            neighbours[b].add(a)
    weighted = Counter()
    for (a, b), weight in edge_weights.items():
        weighted[a] += weight
        weighted[b] += weight
    nodes = [
        {
            "label": label,
            "category": categories[label],
            "degree": len(neighbours[label]),
            "weighted_degree": weighted[label],
            "neighbour_categories": len({categories[n] for n in neighbours[label]}),
        }
        for label in neighbours
    ]
    nodes.sort(key=lambda n: (-n["degree"], -n["weighted_degree"], n["label"]))
    strongest = None
    if edge_weights:
        (a, b), weight = sorted(edge_weights.items(), key=lambda kv: (-kv[1], kv[0]))[0]
        strongest = {"a": a, "b": b, "weight": weight}
    rarest = sorted(
        (n for n in nodes if n["degree"] > 0),
        key=lambda n: (n["degree"], n["weighted_degree"], n["label"]),
    )[0] if nodes else None
    bridge = sorted(
        nodes,
        key=lambda n: (-n["neighbour_categories"], -n["degree"], n["label"]),
    )[0] if nodes else None
    avg_degree = (sum(n["degree"] for n in nodes) / len(nodes)) if nodes else 0.0
    return {
        "nodes": nodes,
        "node_count": len(nodes),
        "edge_count": len(edge_weights),
        "avg_degree": round(avg_degree, 1),
        "strongest_pair": strongest,
        "rarest_node": rarest,
        "bridge_node": bridge,
        "piece_count": len(data["pieces"]),
    }


def note_key(degree, max_degree):
    if max_degree and degree >= 0.75 * max_degree:
        return "note_a"
    if max_degree and degree >= 0.45 * max_degree:
        return "note_b"
    return "note_c"


def result_dict(exploration, data):
    top = exploration["nodes"][:12]
    max_degree = top[0]["degree"] if top else 0
    return {
        "ok": True,
        "agente": "ara1358",
        "metrics": [
            str(exploration["node_count"]),
            str(exploration["edge_count"]),
            f"{exploration['avg_degree']:.1f}",
        ],
        "curiosities": {
            "strongest_pair": exploration["strongest_pair"],
            "rarest_node": exploration["rarest_node"]["label"] if exploration["rarest_node"] else None,
            "bridge_node": exploration["bridge_node"]["label"] if exploration["bridge_node"] else None,
        },
        "items": [
            {
                "title": n["label"],
                "meta": f"{n['category']} · weighted {n['weighted_degree']}",
                "value": str(n["degree"]),
                "note": note_key(n["degree"], max_degree),
            }
            for n in top
        ],
        "input": data,
    }


def report(exploration, lang="en", demo=False):
    headers = {
        "en": ("ARA 1358 — Craft Explorer", "ARA 1358 — Craft Explorer (demo, 2026-12-17)"),
        "pt": ("ARA 1358 — Explorador de Artesanato", "ARA 1358 — Explorador de Artesanato (demonstração, 2026-12-17)"),
        "es": ("ARA 1358 — Explorador de Artesanía", "ARA 1358 — Explorador de Artesanía (demostración, 2026-12-17)"),
    }
    header = headers.get(lang, headers["en"])[1 if demo else 0]
    lines = [header]
    for n in exploration["nodes"][:12]:
        lines.append(
            f"- {n['label']:<22} {n['category']:<10} degree {n['degree']:>2}  weighted {n['weighted_degree']}"
        )
    pair = exploration["strongest_pair"]
    if pair:
        lines.append(f"strongest pair: {pair['a']} + {pair['b']} (x{pair['weight']})")
    if exploration["rarest_node"]:
        lines.append(f"rarest node: {exploration['rarest_node']['label']}")
    if exploration["bridge_node"]:
        lines.append(f"bridge node: {exploration['bridge_node']['label']}")
    lines.append(
        f"{exploration['piece_count']} pieces · {exploration['node_count']} nodes · "
        f"{exploration['edge_count']} connections · avg degree {exploration['avg_degree']:.1f}"
    )
    return "\n".join(lines) + "\n"


def grafico_svg(exploration):
    """Deterministic SVG bar chart of node degrees (top 12)."""
    from xml.sax.saxutils import escape

    top = exploration["nodes"][:12]
    height = 96 + len(top) * 54
    max_degree = max((n["degree"] for n in top), default=1) or 1
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" font-family="sans-serif">',
        '<rect width="900" height="100%" fill="#200d16"/>',
        '<text x="40" y="48" font-size="26" font-weight="bold" fill="#f7f2ea">'
        "ARA 1358 — Craft Explorer · node degree</text>",
    ]
    for i, n in enumerate(top):
        y = 76 + i * 54
        width = round(n["degree"] / max_degree * 460)
        color = "#d94f8e" if i % 2 == 0 else "#f08a4b"
        parts.append(
            f'<text x="40" y="{y + 20}" font-size="16" fill="#e8dccb">{escape(n["label"])}</text>'
        )
        parts.append(f'<rect x="340" y="{y}" width="{width}" height="26" rx="8" fill="{color}"/>')
        parts.append(
            f'<text x="{352 + width}" y="{y + 20}" font-size="16" font-weight="bold" '
            f'fill="#f7f2ea">{n["degree"]}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"

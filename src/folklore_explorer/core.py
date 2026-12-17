"""Connection graph from shared traits and motifs."""

def demo_entities():
    return [
        {"name": "Saci", "region": "Southeast",
         "traits": ["trickster", "one-legged", "whirlwind"], "motifs": ["forest", "night"]},
        {"name": "Curupira", "region": "Amazon Basin",
         "traits": ["forest guardian", "reversed feet"], "motifs": ["forest", "protection"]},
        {"name": "Caipora", "region": "Northeast",
         "traits": ["forest guardian", "rider"], "motifs": ["forest", "animals"]},
        {"name": "Iara", "region": "Amazon Basin",
         "traits": ["river singer", "enchanter"], "motifs": ["river", "night"]},
        {"name": "Boto", "region": "Amazon Basin",
         "traits": ["shape-shifter", "enchanter"], "motifs": ["river", "festival"]},
        {"name": "Headless Mule", "region": "Southeast",
         "traits": ["night rider", "cursed"], "motifs": ["night", "fire"]},
    ]

def _tags(entity):
    return set(entity.get("traits", [])) | set(entity.get("motifs", []))

def connections(entities):
    edges = []
    for i in range(len(entities)):
        for j in range(i + 1, len(entities)):
            shared = sorted(_tags(entities[i]) & _tags(entities[j]))
            if shared:
                edges.append({"a": entities[i]["name"], "b": entities[j]["name"], "shared": shared})
    return edges

def curiosity(entity, degree):
    return float(min(100, degree * 15 + len(entity.get("traits", [])) * 5
                     + len(entity.get("motifs", [])) * 5))

def tier(degree):
    return "hub" if degree >= 3 else "linked" if degree >= 1 else "isolated"

def explore(entities):
    if not entities:
        raise ValueError("no entities")
    names = [e.get("name", "") for e in entities]
    if any(not n for n in names) or len(set(names)) != len(names):
        raise ValueError("entities need unique names")
    edges = connections(entities)
    degree = {n: 0 for n in names}
    for e in edges:
        degree[e["a"]] += 1
        degree[e["b"]] += 1
    items = []
    for e in entities:
        d = degree[e["name"]]
        items.append({"name": e["name"], "score": curiosity(e, d), "status": tier(d),
                      "meta": f"{e.get('region', '')} · {d} connections"})
    items.sort(key=lambda i: (-i["score"], i["name"]))
    mean = round(sum(i["score"] for i in items) / len(items), 1)
    return {"count": len(items), "mean_score": mean, "top": items[0]["name"],
            "flagged": sum(1 for i in items if i["status"] == "isolated"),
            "connections": len(edges), "edges": edges, "items": items}

def chart_svg(entities=None):
    s = explore(entities or demo_entities())
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 420" font-family="sans-serif">',
           '<rect width="900" height="420" fill="#0b0618"/>',
           '<text x="40" y="48" font-size="26" font-weight="bold" fill="#f3efff">'
           'ARA 1378 — Folklore Explorer · curiosity score</text>']
    for i, it in enumerate(s["items"]):
        y = 84 + i * 52
        w = int(it["score"] * 5.2)
        out.append(f'<text x="40" y="{y + 18}" font-size="16" fill="#c4b5fd">{it["name"]}</text>')
        out.append(f'<rect x="330" y="{y}" width="{w}" height="24" rx="12" fill="#a78bfa"/>')
        out.append(f'<text x="{342 + w}" y="{y + 18}" font-size="16" fill="#f3efff">{it["score"]:.1f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"

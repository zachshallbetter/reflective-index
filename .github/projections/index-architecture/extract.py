"""Project the imports between Reflective Index's top-level Python modules."""
import ast
import json
from pathlib import Path
import sys

PACKAGE = Path("src/reflective_index")
PRESENTATION = {
    "cli": ("entry-point", "terminal"),
    "mcp": ("entry-point", "plug"),
    "graph": ("index", "database"),
    "indexstore": ("extractor", "search"),
    "python_extractor": ("extractor", "code"),
    "swift_extractor": ("extractor", "code"),
}


def main():
    request = json.load(sys.stdin)
    if request["protocolVersion"] != 0 or request["capabilities"]["trusted"] is not True:
        raise ValueError("Expected a trusted Projections v0 extraction request")

    root = Path(request["repository"]["root"])
    paths = {
        path.stem: path.relative_to(root)
        for path in sorted((root / PACKAGE).glob("*.py"))
        if path.stem != "__init__"
    }
    if not paths:
        raise ValueError("No Reflective Index modules were found")

    entities = []
    relationships = []
    for module, path in paths.items():
        source = path.as_posix()
        tree = ast.parse((root / path).read_text(encoding="utf-8"))
        kind, icon = PRESENTATION.get(module, ("module", "module"))
        entities.append({
            "id": f"module:{module}",
            "kind": kind,
            "label": module,
            "data": {"language": "Python", "icon": icon},
            "evidence": [{"kind": "source", "source": source}],
        })
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.level == 1:
                imports.update([node.module] if node.module else [alias.name for alias in node.names])
        for dependency in sorted(imports & paths.keys()):
            relationships.append({
                "id": f"imports:{module}:{dependency}",
                "kind": "depends-on",
                "from": f"module:{module}",
                "to": f"module:{dependency}",
                "evidence": [{"kind": "source-import", "source": source}],
            })

    json.dump({
        "protocolVersion": 0,
        "schema": "architecture/v0",
        "entities": entities,
        "relationships": relationships,
    }, sys.stdout)


if __name__ == "__main__":
    main()

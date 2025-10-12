# TODO: This module requires refactor and logic update
import json
import sys
import pathlib as pl

from config.path import MERMAID_REPORT_PATH, REPORT_DIR_PATH, JSON_REPORT_PATH

# Keys in JSON representing relationships
RELATION_KEYS = {
  "imports",
  "objects",
  "vars",
  "methods",
  "attributes",
  "functions",
  "classes",
}


class JsontoMermaid:
  def __init__(self) -> None:
    pass

  def walk(self, obj, parent=None, edges=None, edge_label=None):
    """
    Recursive traversal of JSON:
    - Adds edges with labels for relationship keys
    - Uses exact JSON keys as node names
    - Prevents duplicate edges
    """
    if edges is None:
      edges = []
    seen_edges = set()

    def _walk(o, parent, edge_label):
      if isinstance(o, dict):
        for k, v in o.items():
          if k in RELATION_KEYS:
            _walk(v, parent, edge_label=k)
          else:
            child = k
            if (
              parent
              and (parent != child)
              and (parent, child, edge_label) not in seen_edges
            ):
              edges.append((parent, child, edge_label))
              seen_edges.add((parent, child, edge_label))
            _walk(v, child, None)

      elif isinstance(o, list):
        for item in o:
          if isinstance(item, (dict, list)):
            _walk(item, parent, edge_label)
          else:
            child = str(item)
            if (
              parent
              and (parent != child)
              and (parent, child, edge_label) not in seen_edges
            ):
              edges.append((parent, child, edge_label))
              seen_edges.add((parent, child, edge_label))

      else:
        child = str(o)
        if parent and (parent != child) and (parent, child, edge_label) not in seen_edges:
          edges.append((parent, child, edge_label))
          seen_edges.add((parent, child, edge_label))

    _walk(obj, parent, edge_label)
    return edges

  def escape_label(self, label: str) -> str:
    """Escape underscores for Mermaid so text renders literally."""
    return label.replace("_", "\\_")

  def convert(self, json_path: pl.Path, output_path: pl.Path = \
      pl.Path(REPORT_DIR_PATH, "graph.md"), direction="TD"):
    with open(json_path, encoding="utf-8") as f:
      data = json.load(f)

    edges = self.walk(data, parent="file")

    # Deterministic node order: first appearance in edges
    nodes = []
    seen_nodes = set()
    for src, tgt, _ in edges:
      for node in (src, tgt):
        if node not in seen_nodes:
          nodes.append(node)
          seen_nodes.add(node)

    lines = ["```mermaid", f"graph {direction}", ""]
    for node in nodes:
      safe_label = self.escape_label(node)
      lines.append(f'{node}["{safe_label}"]')
    lines.append("")

    for src, tgt, lbl in edges:
      if lbl:
        lines.append(f"{src} -->|{lbl}| {tgt}")
      else:
        lines.append(f"{src} --> {tgt}")
    lines.append("```")

    with open(output_path, "w", encoding="utf-8") as f:
      f.write("\n".join(lines))

    print(f"Mermaid diagram saved to {output_path}")


if __name__ == "__main__":
  if len(sys.argv) == 1:
    print("Required params not provided, running this instead: " \
      "python3 json2md.py ${workspaceFolder}/report/json/file.json " \
        "${workspaceFolder}/report/mermaid/file.md TD")
  json_path = pl.Path(sys.argv[1]) if len(sys.argv) > 1 else \
    pl.Path(JSON_REPORT_PATH, "file.json")
  output_path = pl.Path(sys.argv[2]) if len(sys.argv) > 2 else \
    pl.Path(MERMAID_REPORT_PATH, "file.md")
  direction = sys.argv[3] if len(sys.argv) > 3 else "TD"
  JsontoMermaid().convert(json_path, output_path, direction)


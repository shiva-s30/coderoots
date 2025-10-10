import ast
import pathlib as pl

from typing import TypeGuard

class ObjectNodeTracer:
  def __init__(self, path: pl.Path) -> None:
    self.path = path
    self.module_report = {
      "imports": [],
      "objects": {
        "vars": [],
        "functions": {},
        "classes": {},
      }
    }

  def _is_name(self, target) -> TypeGuard[ast.Name]:
    return isinstance(target, ast.Name)

  def _is_cls_attribute(self, target) -> TypeGuard[ast.Attribute]:
    return isinstance(target, ast.Attribute) and self._is_name(target.value)

  def collect_node_assignments(self, nodes) -> tuple[list, list]:
    """iterate through the nodes and collect assignments such as variables/attributes"""
    attrs, local_vars = [], []
    for node in nodes:
      if isinstance(node, ast.Assign):
        for t in node.targets:
          if self._is_cls_attribute(t):
            attrs.append(t.attr)
          elif self._is_name(t):
            local_vars.append(t.id)
      elif isinstance(node, ast.AnnAssign):
        t = node.target
        if self._is_cls_attribute(t):
          attrs.append(t.attr)
        elif self._is_name(t):
          local_vars.append(t.id)
      elif isinstance(node, ast.AugAssign):
        t = node.target
        if self._is_cls_attribute(t):
          attrs.append(t.attr)
        elif self._is_name(t):
          local_vars.append(t.id)
      elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        if hasattr(node, "body") and node.body:
          attrs, local_vars = self.collect_node_assignments(node.body)

    return attrs, local_vars

  def parse_tree(self, tree) -> None:
    for node in tree.body:
      if isinstance(node, ast.Import):
        for alias in node.names:
          self.module_report["imports"].append(alias.name)
      elif isinstance(node, ast.ImportFrom):
        module_name = node.module if node.module is not None else ""
        for alias in node.names:
          if module_name:
            self.module_report["imports"].append(f"{module_name}.{alias.name}")
          else:
            self.module_report["imports"].append(alias.name)
      elif isinstance(node, (ast.Assign, ast.AnnAssign)):
        # for regular/annotated assignments
        if isinstance(node, ast.Assign):
          targets = node.targets
        else:
          targets = [node.target]
        for t in targets:
          if isinstance(t, ast.Name):
            self.module_report["objects"]["vars"].append(t.id)
      elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        _, func_vars = self.collect_node_assignments(node.body)
        self.module_report["objects"]["functions"][node.name] = {"vars": func_vars}
      elif isinstance(node, ast.ClassDef):
        cls_name = node.name
        cls_vars = []
        cls_methods = {}

        for memb in node.body:
          if isinstance(memb, (ast.FunctionDef, ast.AsyncFunctionDef)):
            method_attrs, method_vars = self.collect_node_assignments(memb.body)
            cls_methods[memb.name] = {
              "vars": method_vars,
              "attributes": method_attrs,
            }
          elif isinstance(memb, (ast.Assign, ast.AnnAssign)):
            if isinstance(memb, ast.Assign):
              targets = memb.targets
            else:
              targets = [memb.target]
            for t in targets:
              if isinstance(t, ast.Name):
                cls_vars.append(t.id)

        self.module_report["objects"]["classes"][cls_name] = {
          "vars": cls_vars,
          "methods": cls_methods,
        }

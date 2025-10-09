import ast
import json
import pathlib as pl

from config.path import TEST_DIR_PATH, REPORT_DIR_PATH
from config.schema import Report

class ObjectNodeTracer:
  def __init__(self, path) -> None:
    self.path = path
    self.module_report = {
      "imports": [],
      "objects": {
        "vars": [],
        "functions": {},
        "classes": {},
      }
    }
    self._module_name = self.path.name.strip(".py")

  def is_name_target(self, target) -> bool:
    return isinstance(target, ast.Name)

  def is_self_attribute_target(self, target) -> bool:
    return isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "self"

  def collect_assignments_in_nodes(self, nodes, attributes_out, vars_out) -> None:
    """Walk AST nodes (preserving order) and record assignments."""
    for node in nodes:
      if isinstance(node, ast.Assign):
        for t in node.targets:
          if self.is_self_attribute_target(t):
            attributes_out.append(t.attr)
          elif self.is_name_target(t):
            vars_out.append(t.id)
      elif isinstance(node, ast.AnnAssign):
        t = node.target
        if self.is_self_attribute_target(t):
          attributes_out.append(t.attr)
        elif self.is_name_target(t):
          vars_out.append(t.id)
      elif isinstance(node, ast.AugAssign):
        t = node.target
        if self.is_self_attribute_target(t):
          attributes_out.append(t.attr)
        elif self.is_name_target(t):
          vars_out.append(t.id)
      elif isinstance(node, (ast.If, ast.For, ast.While, ast.With, ast.Try)):
        if hasattr(node, "body") and node.body:
          self.collect_assignments_in_nodes(node.body, attributes_out, vars_out)
        if hasattr(node, "orelse") and node.orelse:
          self.collect_assignments_in_nodes(node.orelse, attributes_out, vars_out)
        if isinstance(node, ast.Try):
          if node.handlers:
            for h in node.handlers:
              if hasattr(h, "body") and h.body:
                self.collect_assignments_in_nodes(h.body, attributes_out, vars_out)
          if node.finalbody:
            self.collect_assignments_in_nodes(node.finalbody, attributes_out, vars_out)
      elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        if hasattr(node, "body") and node.body:
          self.collect_assignments_in_nodes(node.body, attributes_out, vars_out)

  def generate_report(self):
    with open(self.path, "r") as f:
      src = f.read()
    tree = ast.parse(src, filename=self.path)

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
        if isinstance(node, ast.Assign):
          targets = node.targets
        else:
          targets = [node.target]
        for t in targets:
          if isinstance(t, ast.Name):
            self.module_report["objects"]["vars"].append(t.id)
      elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        func_vars = []
        self.collect_assignments_in_nodes(node.body, [], func_vars)
        self.module_report["objects"]["functions"][node.name] = {"vars": func_vars}
      elif isinstance(node, ast.ClassDef):
        cls_name = node.name
        cls_vars = []
        cls_methods = {}

        for memb in node.body:
          if isinstance(memb, (ast.FunctionDef, ast.AsyncFunctionDef)):
            method_vars = []
            method_attrs = []
            self.collect_assignments_in_nodes(memb.body, method_attrs, method_vars)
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

    return {self._module_name: self.module_report}

class ReportValidator:
  """Validate the report generated with the `Report` schema """
  def __init__(self, report: dict) -> None:
    self.report = report
    self.__validated_model = None

  @property
  def validated_model(self):
    try:
      self.__validated_model = Report.model_validate(self.report)
    except Exception as ex:
      print(ex)
    return self.__validated_model

if __name__ == "__main__":
  module_file_path = pl.Path(TEST_DIR_PATH, "1.py")
  report = ObjectNodeTracer(module_file_path).generate_report()
  ReportValidator(report).validated_model

  out_path = pl.Path(REPORT_DIR_PATH, module_file_path.name.replace(".py", ".json"))
  with open(out_path, "w") as f:
    json.dump(report, f, indent=2)

  print(json.dumps(report, indent=2))

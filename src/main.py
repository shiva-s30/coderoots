import sys
import ast
import json
import pathlib as pl
import typing as t

from config.path import TEST_DIR_PATH, REPORT_DIR_PATH
from tracer import ObjectNodeTracer
from validator import ReportValidator

class CodeRoots:
  def __init__(self, path) -> None:
    self.path = path
    self._module_name = self.path.name.strip(".py")

  def generate_report(self) -> dict[str, dict]:
    with open(self.path, "r") as f:
      src = f.read()

    # parse the module soure code and produce a tree
    tree = ast.parse(src, filename=self._module_name)

    # parse the module soure code and produce a report
    ont = ObjectNodeTracer(self.path) 
    ont.parse_tree(tree)

    return {self._module_name: ont.module_report}


if __name__ == "__main__":
  file_path = pl.Path(TEST_DIR_PATH, "file.py") # default
  dir_path: t.Optional[pl.Path] = None # default
  if sys.argv and len(sys.argv) > 1:
    if sys.argv[1] == "external":
      dir_path = pl.Path(TEST_DIR_PATH, "external")

  if dir_path and dir_path.exists():
    files = [f for f in dir_path.iterdir() if f.is_file()]
  else:
    files = [file_path]

  for file in files:
    report = CodeRoots(file).generate_report()
    rv = ReportValidator(report)
    rv.validated_model

    out_path = pl.Path(REPORT_DIR_PATH, file.name.replace(".py", ".json"))
    with open(out_path, "w") as f:
      json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))

import ast
import json
import typer
import pathlib as pl

from config.path import JSON_REPORT_PATH, MERMAID_REPORT_PATH
from tracer import ObjectNodeTracer
from validator import ReportValidator
from src.json2md import JsontoMermaid

app = typer.Typer(
  help="Coderoots CLI @ version"
)  # TODO: provide the version number here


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

@app.command()
def run(
  input_path: pl.Path = typer.Option(
    None,
    "-i",
    "--input-path",
    exists=True,
    file_okay=True,
    dir_okay=True,
    help="File/Directory path which contains python files",
  ),
  # TODO: please add these options
  # recursive: bool = typer
  # direction: str = "TD"
  output_format: str = typer.Option(
    "json",
    "-o",
    "--format-output",
    help="output format of the parsed py file",
  ),
):
  report: dict = {}
  if input_path:
    if pl.Path(input_path).is_dir():
      files = list(input_path.rglob("*.py"))
    else:
      files = [input_path]
  else:
    raise Exception("input path not provided")

  for file in files:
    report = CodeRoots(file).generate_report()
    rv = ReportValidator(report)
    rv.validated_model

    json_report_path = pl.Path(JSON_REPORT_PATH, file.name.replace(".py", ".json"))
    with open(json_report_path, "w") as f:
      json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))

    if output_format == "json":
      return
    elif output_format == "mermaid":
      mermaid_report_path = pl.Path(
        MERMAID_REPORT_PATH, file.name.replace(".py", ".md")
      )
      JsontoMermaid().convert(json_report_path, mermaid_report_path, "TD")


if __name__ == "__main__":
  app()

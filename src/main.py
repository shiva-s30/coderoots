import ast
import json
import typer
import pathlib as pl

from src import __version__
from config.path import JSON_REPORT_PATH, MERMAID_REPORT_PATH
from src.tracer import ObjectNodeTracer
from src.validator import ReportValidator
from src.json2md import JsontoMermaid

app = typer.Typer(help=f"Coderoots CLI v{__version__}")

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

@app.callback(invoke_without_command=True)
def main(
  ctx: typer.Context, v: bool = typer.Option(None, "--version", "-v", is_eager=True,
    help="Show version", hidden=True)):
  """Coderoots CLI"""
  if v:
    version()
    raise typer.Exit()
  if ctx.invoked_subcommand is None:
    typer.echo(ctx.get_help())
    raise typer.Exit()

@app.command()
def version():
  if isinstance(__version__, str) and __version__ != "":
    typer.echo(__version__)
    raise typer.Exit()

# TODO: please add these options
  # recursive: bool = typer
  # direction: str = "TD"
@app.command()
def run(
  input_path: pl.Path = typer.Option(None, "-i", "--input-path", exists=True,
    file_okay=True, dir_okay=True,
    help="File/Directory path which contains python files"),
  output_format: str = typer.Option("json", "-o", "--format-output",
    help="output format of the parsed py file")):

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

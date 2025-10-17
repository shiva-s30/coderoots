# coderoots

### Trace dependency tree for objects in python 

tags: productivity, debugging, development, system design flow

CodeRoots [cr] is a CLI designed to visualize python source code into meaningful flowcharts that describes the relationship of various objects in the module.

* It works by parsing the given source file using [`ast`](https://docs.python.org/3.14/library/ast.html#module-ast) and generates a json with the predefined [schema](https://github.com/shiva-s30/coderoots/blob/main/config/schema.py#L24).
* The json can be parsed and converted to [Mermaid diagrams](https://mermaid.js.org/intro/#flowchart) to visualize the dependency tree as flowcharts.

Key features are:

  * Generates a json report/mermaid diagram for given input file/directory
    * If user provides directory path, report is generated for all py files of that directory
  * Includes all kinds of python objects. ex: variables, functions, methods, classes etc.
  * It can develop a report for py scripts locally which includes a complete traceback upto module level
  * User can specify if they prefer json/mermaid as output by referring to the CLI help.

## Usage

* `$ uv sync` -> Installs the CLI in a virtual env and launches the shell
* `cr --help` -> Refer the coderoots CLI documentation

Note: uv supports the execution of cli/scripts without starting a virtual env explicitly.
ex: `uv run cr`

### Example

* `cr run -i ./tests/file.py -o mermaid` -> Sample command to create the mermaid diagram which renders as a flowchart

Sample report created for a test file can be found in the [report](https://github.com/shiva-s30/coderoots/tree/main/report) directory.

Note: template structure of mermaid diagrams may need some improvements.

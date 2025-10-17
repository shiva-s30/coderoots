# coderoots

## Trace dependency tree for objects in python 

tags: productivity-tool, debugging, development, system design flow

* What it does?

  * Generates a json report/mermaid diagram for given input file/directory
    * Mermaid diagrams are created to form a flowchart to visualize the object tree
  * Includes all types of python objects. ex: variables, functions, methods, classes etc.
  * It can develop a report for py scripts locally which includes a complete traceback upto module level

## Usage

* Clone the repo and run the following commands
* `$ uv sync` -> Installs the required dependencies in a virtual env and launches the shell
* `cr --help` -> Refer the coderoots CLI documentation
* `cr run -i ./tests/file.py -o mermaid` -> Sample command to create the mermaid diagram which renders as a flowchart

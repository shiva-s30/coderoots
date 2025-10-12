# coderoots

# TODO: Readme needs update
# TODO: LICENSE file needs to be added
# Trace dependency tree for objects in python 

tags: productivity-tool, debugging, development, system design flow, vscode

* What it does?

  * Generates a tree/graph while hovering on an object in python module
  * Includes all types of python objects. ex: variables, functions, methods, classes etc.
  * It can develop a report for module locally which includes a complete traceback

* VSCode integration

  * It needs to work alongside pylance/python extension. The output of the current framework should display a simple tree just below the pylance extension's output


# Action Plan

* static compiler function - when a module is open, do a quick run to identify all the traces
* maintain a test directory which contains various open source files and test the output

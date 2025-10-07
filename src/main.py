# Implementation: Ordered static parser producing final refined schema
# (no "attributes" for functions, only per-method attributes inside classes)

import ast
import json
import os

file_path = os.path.join("/home/shiva/Workspace/Repo/coderoots", "test.py")


def is_name_target(target):
    return isinstance(target, ast.Name)


def is_self_attribute_target(target):
    return isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "self"


def collect_assignments_in_nodes(nodes, attributes_out, vars_out):
    """Walk AST nodes (preserving order) and record assignments."""
    for node in nodes:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if is_self_attribute_target(t):
                    attributes_out.append(t.attr)
                elif is_name_target(t):
                    vars_out.append(t.id)
        elif isinstance(node, ast.AnnAssign):
            t = node.target
            if is_self_attribute_target(t):
                attributes_out.append(t.attr)
            elif is_name_target(t):
                vars_out.append(t.id)
        elif isinstance(node, ast.AugAssign):
            t = node.target
            if is_self_attribute_target(t):
                attributes_out.append(t.attr)
            elif is_name_target(t):
                vars_out.append(t.id)
        elif isinstance(node, (ast.If, ast.For, ast.While, ast.With, ast.Try)):
            if hasattr(node, "body") and node.body:
                collect_assignments_in_nodes(node.body, attributes_out, vars_out)
            if hasattr(node, "orelse") and node.orelse:
                collect_assignments_in_nodes(node.orelse, attributes_out, vars_out)
            if isinstance(node, ast.Try):
                if node.handlers:
                    for h in node.handlers:
                        if hasattr(h, "body") and h.body:
                            collect_assignments_in_nodes(h.body, attributes_out, vars_out)
                if node.finalbody:
                    collect_assignments_in_nodes(node.finalbody, attributes_out, vars_out)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if hasattr(node, "body") and node.body:
                collect_assignments_in_nodes(node.body, attributes_out, vars_out)


def parse_file_to_schema(path):
    with open(path, "r") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)

    module = os.path.basename(path).rsplit(".", 1)[0]
    imports = []
    top_level_vars = []
    functions = {}
    classes = {}

    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            module_name = node.module if node.module is not None else ""
            for alias in node.names:
                if module_name:
                    imports.append(f"{module_name}.{alias.name}")
                else:
                    imports.append(alias.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            if isinstance(node, ast.Assign):
                targets = node.targets
            else:
                targets = [node.target]
            for t in targets:
                if isinstance(t, ast.Name):
                    top_level_vars.append(t.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            func_vars = []
            collect_assignments_in_nodes(node.body, [], func_vars)
            functions[node.name] = {"vars": func_vars}
        elif isinstance(node, ast.ClassDef):
            cls_name = node.name
            cls_vars = []
            cls_methods = {}

            for memb in node.body:
                if isinstance(memb, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    method_vars = []
                    method_attrs = []
                    collect_assignments_in_nodes(memb.body, method_attrs, method_vars)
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

            classes[cls_name] = {
                "vars": cls_vars,
                "methods": cls_methods,
            }

    schema = {
        module: {
            "imports": imports,
            "objects": {
                "vars": top_level_vars,
                "functions": functions,
                "classes": classes,
            },
        }
    }
    return schema


schema = parse_file_to_schema(file_path)
out_path = os.path.join("/home/shiva/Workspace/Repo/coderoots", "test_schema.json")
with open(out_path, "w") as f:
    json.dump(schema, f, indent=2)

print(json.dumps(schema, indent=2))

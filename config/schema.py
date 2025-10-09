from typing import Dict, List
from pydantic import BaseModel, RootModel

class Function(BaseModel):
  vars: List[str]

class Method(BaseModel):
  vars: List[str]
  attributes: List[str]

class Class(BaseModel):
  vars: List[str]
  methods: Dict[str, Method]

class Object(BaseModel):
  vars: List[str]
  functions: Dict[str, Function]
  classes: Dict[str, Class]

class Module(BaseModel):
  imports: List[str]
  objects: Object

class Report(RootModel[Dict[str, Module]]):
  pass

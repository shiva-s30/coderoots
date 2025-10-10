from typing import Dict, List
from pydantic import BaseModel, RootModel

class FunctionSchema(BaseModel):
  vars: List[str]

class MethodSchema(BaseModel):
  vars: List[str]
  attributes: List[str]

class ClassSchema(BaseModel):
  vars: List[str]
  methods: Dict[str, MethodSchema]

class ObjectSchema(BaseModel):
  vars: List[str]
  functions: Dict[str, FunctionSchema]
  classes: Dict[str, ClassSchema]

class ModuleSchema(BaseModel):
  imports: List[str]
  objects: ObjectSchema

class ReportSchema(RootModel[Dict[str, ModuleSchema]]):
  pass

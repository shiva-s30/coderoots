```mermaid
graph TD

file["file"]
math["math"]
gl["gl"]
get_root["get\_root"]
r["r"]
A["A"]
__init__["\_\_init\_\_"]
c["c"]
v1["v1"]
v2["v2"]
operation["operation"]

file -->|imports| math
file -->|vars| gl
file -->|functions| get_root
get_root -->|vars| r
file -->|classes| A
A -->|methods| __init__
__init__ -->|vars| c
__init__ -->|attributes| v1
__init__ -->|attributes| v2
A -->|methods| operation
```
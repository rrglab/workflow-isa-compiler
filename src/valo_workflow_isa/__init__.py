"""Static Workflow ISA compiler; no execution engine is included."""
from .compiler import CompileError, compile_graph

__all__ = ["CompileError", "compile_graph"]

"""
ast_parser.py

Small helpers for reading Python source files and converting them into an
Abstract Syntax Tree (AST) representation.
"""

from __future__ import annotations

import ast


class CodeSyntaxError(ValueError):
    """
    Raised when the provided code cannot be parsed as valid Python.

    We use a custom exception so the UI can show a friendly message without
    crashing the server.
    """


def read_code(file_path: str) -> str:
    """
    Read and return Python source code from a file.

    Args:
        file_path: Path to a .py file.

    Returns:
        The file contents as a string.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def get_ast_structure(code: str) -> str:
    """
    Convert Python source code into an AST and return a stable string form.

    We return `ast.dump(...)` so it can be compared as plain text. This is a
    simple approach that works well for learning and small projects.

    Args:
        code: Python source code as a string.

    Returns:
        A string representation of the AST via ast.dump().
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        # Convert Python's SyntaxError into a friendlier exception type for callers.
        raise CodeSyntaxError("The uploaded Python file contains a syntax error.") from e
    # include_attributes=False removes line/column info so formatting changes
    # (like extra newlines) don't dominate the similarity score.
    return ast.dump(tree, annotate_fields=True, include_attributes=False)

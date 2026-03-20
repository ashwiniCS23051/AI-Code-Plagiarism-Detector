"""
detector.py

Entry point for the AI Code Plagiarism Detector.

It compares two Python programs by:
1) Parsing them into AST (Abstract Syntax Tree) dumps
2) Computing cosine similarity between the AST dump texts
"""

from __future__ import annotations

import os

from ast_parser import get_ast_structure, read_code
from similarity import calculate_similarity


def classify_plagiarism(score_percent: float) -> str:
    """
    Classify plagiarism level based on the similarity percentage.

    LOW    : < 40%
    MEDIUM : 40% - 70% (inclusive)
    HIGH   : > 70%
    """
    if score_percent < 40.0:
        return "LOW"
    if score_percent <= 70.0:
        return "MEDIUM"
    return "HIGH"


def main() -> None:
    project_root = os.path.dirname(os.path.abspath(__file__))
    file1 = os.path.join(project_root, "dataset", "code1.py")
    file2 = os.path.join(project_root, "dataset", "code2.py")

    code1 = read_code(file1)
    code2 = read_code(file2)

    ast1 = get_ast_structure(code1)
    ast2 = get_ast_structure(code2)

    score = calculate_similarity(ast1, ast2)
    level = classify_plagiarism(score)

    print(f"Plagiarism Score: {score:.2f}%")
    print(f"Plagiarism Level: {level}")


if __name__ == "__main__":
    main()

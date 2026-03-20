"""
app.py

Simple Flask web UI for the AI Code Plagiarism Detector.

Users upload two Python files, and we:
1) Parse both into AST dumps (ast_parser.py)
2) Compare the AST dumps using cosine similarity (similarity.py)
3) Display the plagiarism score + level
"""

from __future__ import annotations

from flask import Flask, render_template, request

from ast_parser import CodeSyntaxError, get_ast_structure
from detector import classify_plagiarism
from similarity import calculate_similarity

app = Flask(__name__)


def _read_uploaded_file(file_storage) -> str:
    """
    Read an uploaded file (Werkzeug FileStorage) as UTF-8 text.

    We keep it simple and assume Python source files are text. If decoding fails,
    we raise a ValueError with a friendly message.
    """
    try:
        return file_storage.read().decode("utf-8")
    except UnicodeDecodeError as e:
        raise ValueError("Please upload a valid UTF-8 encoded .py file.") from e


@app.get("/")
def index():
    return render_template("index.html", score=None, level=None, error=None)


@app.post("/check")
def check():
    file1 = request.files.get("file1")
    file2 = request.files.get("file2")

    if not file1 or not file2 or file1.filename == "" or file2.filename == "":
        return render_template(
            "index.html",
            score=None,
            level=None,
            error="Please select two Python (.py) files.",
        )

    if not file1.filename.lower().endswith(".py") or not file2.filename.lower().endswith(".py"):
        return render_template(
            "index.html",
            score=None,
            level=None,
            error="Only .py files are supported.",
        )

    try:
        code1 = _read_uploaded_file(file1)
        code2 = _read_uploaded_file(file2)

        try:
            ast1 = get_ast_structure(code1)
        except CodeSyntaxError:
            return render_template(
                "index.html",
                score=None,
                level=None,
                error=(
                    f'"{file1.filename}" contains a syntax error. '
                    "Please upload a valid Python program."
                ),
            )

        try:
            ast2 = get_ast_structure(code2)
        except CodeSyntaxError:
            return render_template(
                "index.html",
                score=None,
                level=None,
                error=(
                    f'"{file2.filename}" contains a syntax error. '
                    "Please upload a valid Python program."
                ),
            )

        score = calculate_similarity(ast1, ast2)
        level = classify_plagiarism(score)

        return render_template("index.html", score=score, level=level, error=None)
    except ValueError as e:
        return render_template("index.html", score=None, level=None, error=str(e))


if __name__ == "__main__":
    # Run the development server.
    # Visit: http://127.0.0.1:5000
    app.run(host="127.0.0.1", port=5000, debug=True)

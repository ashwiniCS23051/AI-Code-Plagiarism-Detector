# AI Code Plagiarism Detector

## Overview
This project detects plagiarism between **two Python source files** by comparing their
**AST (Abstract Syntax Tree)** structures and computing a **cosine similarity** score.

It is intended to be simple and beginner-friendly.

## How AST-based plagiarism detection works
Instead of comparing raw source code text (which is sensitive to formatting and variable names),
we:

1. Parse each Python file using Python's built-in `ast` module.
2. Convert the AST into a string representation using `ast.dump(...)`.
3. Treat those AST dump strings as text and compute similarity using:
   - `CountVectorizer` (bag-of-words)
   - `cosine_similarity`

This approach often detects structural similarity even when code is reformatted.

## Project structure
```
AI-Code-Plagiarism-Detector/
├── dataset/
│   ├── code1.py
│   └── code2.py
├── ast_parser.py
├── similarity.py
├── detector.py
├── requirements.txt
└── README.md
```

## Installation
1. (Recommended) Create and activate a virtual environment.

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run
From the project root:
```bash
python detector.py
```

You should see output like:
- `Plagiarism Score: XX.XX%`
- `Plagiarism Level: LOW|MEDIUM|HIGH`

## Plagiarism levels
- **LOW**: < 40%
- **MEDIUM**: 40% to 70%
- **HIGH**: > 70%

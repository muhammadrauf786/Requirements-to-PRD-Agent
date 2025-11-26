# Autonomous Spec Compiler (Requirements to PRD Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This tool acts as an automated Product Manager. It takes rough, unstructured notes, brainstorms, or meeting transcripts and converts them into a polished, professional Product Requirements Document (PRD) in Markdown format.

## Features
- **Raw Ingestion:** Reads messy input from a text file.
- **LLM Structuring:** Uses a specialized PM prompt to organize chaos into Executive Summary, Features, and Tech Specs.
- **Markdown Output:** Generates a ready-to-use `.md` file.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the agent by pointing it to a text file containing raw notes:
```bash
python src/prd_compiler.py --input raw_notes.txt --output Generated_PRD.md
```

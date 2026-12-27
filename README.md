# Requirements to PRD Agent: AI PRD Generator in Python

A small Python command line experiment that turns rough notes into a Markdown product requirements document: a language model, prompted as a Technical Product Manager, is asked for a title, executive summary, functional requirements, technical specifications, and out of scope.

Full write-up: https://muhammadrauf.com/ai-prd-generator-requirements-to-prd-python/

## Scope, read first

This is a PRD drafting sketch, not an approved requirements record. Without the model package or API key it writes a mock PRD file and still prints a success banner with exit zero. Empty notes are accepted. Model errors are written into the output file as an error document, also with success exit. The prompt asks for no problem, evidence, users, goals, metrics, prioritization, or open questions, and never tells the model to flag gaps instead of inventing detail. Notes are pasted into the prompt without delimiters and output Markdown is not sanitized. Live draft quality was not verified in the 2026-12-27 check because the model package was unavailable.

## Features

- Reads raw notes from a text file
- PM system prompt for structured Markdown PRD sections
- Bundled example notes: profile picture upload feature
- Writes the draft to a Markdown output file

## Installation

```bash
git clone https://github.com/muhammadrauf786/Requirements-to-PRD-Agent.git
cd Requirements-to-PRD-Agent
pip install -r requirements.txt
python src/prd_compiler.py --input raw_notes.txt --output Generated_PRD.md
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the mock PRD with success banner and exit zero when the package is missing, empty notes accepted, missing input file failing clearly with exit one, fake empty choices and empty content written as error documents, and a script tag in notes copied verbatim into the mock summary.

## Limitations

- Mock PRD file plus success banner and exit zero when package or key is missing
- Empty and very long notes accepted, no length, cost, or context guard
- No problem, evidence, users, goals, metrics, prioritization, or open questions in the prompt
- No instruction to mark assumptions or leave unknowns open
- Notes pasted into the prompt without delimiters, output Markdown not sanitized
- Error text written as the output document, success exit
- No finish reason check, 800 token cap can truncate silently
- Hardcoded dated model, unpinned dependency, no timeout, retry, or temperature
- One import test only

## Contributing

See CONTRIBUTING.md. Prompt and failure behaviour changes need tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/

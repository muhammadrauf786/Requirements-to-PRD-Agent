# Contributing

Thanks for your interest in Requirements to PRD Agent.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for prompt, section, or failure behaviour changes.
- Missing package or key must fail clearly, never write a mock PRD with a success banner.
- Add tests with fake model replies for empty notes, error replies, and truncated output.
- Use synthetic notes only. Never commit real product plans or API keys.

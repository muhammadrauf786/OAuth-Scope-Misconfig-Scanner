# Contributing

Thanks for your interest in the OAuth Scope Misconfig Scanner.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for rule or verdict changes.
- Add tests for narrow scopes, provider specific broad scopes, and string scope lists.
- Synthetic configs only, never real secrets or tokens.

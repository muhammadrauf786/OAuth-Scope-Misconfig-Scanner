# AI OAuth Config Auditor

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The AI OAuth Config Auditor scans JSON configuration files defining OAuth applications to detect over-privileged scopes. It uses an AI analysis step via OpenAI to evaluate whether the requested scopes (e.g., `user:email`, `repo`, `mail.read`) are justified by the stated purpose of the application.

## Features
- **Config Parsing:** Reads application metadata and OAuth scopes from JSON.
- **Rule Engine:** Flags high-risk scopes instantly.
- **AI Contextual Audit:** Evaluates the necessity of scopes based on the app's description.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the auditor against a mock OAuth config JSON:
```bash
python src/oauth_auditor.py --config oauth_apps.json
```

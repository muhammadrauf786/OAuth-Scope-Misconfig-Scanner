# Product Requirements Document (PRD)

**Project Title:** AI OAuth Config Auditor
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** Cloud Engineers, Security Analysts.

## 1. Executive Summary & Objective
The AI OAuth Config Auditor scans OAuth configuration files (or mocked API responses) to detect over-privileged scopes. It uses OpenAI to analyze the requested scopes against the stated application purpose, warning administrators if a low-privilege app is requesting full read/write access to sensitive data (e.g., email or drive contents).

## 2. Core Features & Capabilities
- **Config Parsing:** Reads JSON configuration files defining OAuth scopes and app descriptions.
- **Rule Engine:** Flags known dangerous scopes (e.g., `https://mail.google.com/`, `repo`).
- **AI Contextual Audit:** Evaluates if the requested scopes are justified by the app's stated purpose.
- **Reporting:** JSON-formatted audit report with risk ratings.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`, `sys`

### 3.1 Required Directory Structure
```text
OAuth_Scope_Misconfig_Scanner/
├── OAuth_Scope_Misconfig_Scanner_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── oauth_auditor.py
└── tests/
    └── test_oauth_auditor.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Identity and Access Management (IAM) focus.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for OAuth config auditor`.
  - **Commit 2:** Message: `Add JSON parsing and basic scope blacklisting`.
  - **Commit 3:** Message: `Integrate LLM contextual audit for over-privileged scopes`.

## 5. Security & Edge Cases
- **Data Safety:** Ensure no actual client secrets are sent to the LLM—only the app descriptions and scope arrays.

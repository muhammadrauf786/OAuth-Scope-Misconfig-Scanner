# OAuth Scope Misconfig Scanner: Over-Privileged Scope Checks, Honest Limits

A small Python auditor that reads a JSON file of OAuth applications, flags requested scopes containing five dangerous strings, and optionally asks a model whether the stated purpose justifies the request. It is a conversation starter for least privilege reviews, not a certification of an OAuth estate.

Full write-up: https://muhammadrauf.com/oauth-scope-scanner-python-least-privilege/

## Honest scope, read first

Verified on 2026-12-27 by running the tool and probing the rule engine directly: matching is substring search against five entries, the full Gmail scope address, repo, admin:org, user:email, and directory.readwrite.all. Narrow scopes public_repo and repo:status are flagged for containing repo, as are invented repository:read and myrepo. Broad scopes workflow, admin:enterprise, write:org, Gmail modify, full Drive, Mail.ReadWrite, Files.ReadWrite.All, and offline_access pass clean. One extra letter, users:email, evades the user:email rule. There is no provider field, so scope meaning, included narrower scopes, and narrow alternatives are unknown to both rules and model. The model judges a self written purpose statement; name, purpose, and scopes reach the prompt verbatim, planted instruction text included, although extra config fields such as a secret field are ignored and not sent. The model reply is not schema validated: a string boolean, an invented CRITICAL risk level, and a JSON list were accepted unchanged, while empty content, non JSON text, and empty choices became error dictionaries in the audit field. A space separated scope string, the native OAuth format, iterates character by character and flags nothing. Numeric or null scopes crash, a top level JSON list crashes, an empty apps list reports success, findings exit zero, and banner lines print before JSON. Requested versus granted scopes, grant and client type, token lifetime, audience, redirect URIs, incremental authorization, scope combinations, and exercised scope usage are never examined. Live model behaviour was not verified; fake replies forced those failures.

## Features

- Five dangerous scope substring rules with case insensitive matching
- Optional model audit of purpose versus requested scopes
- JSON report per application
- One unit test covering safe scopes and two dangerous scopes

## Installation

```bash
git clone https://github.com/muhammadrauf786/OAuth-Scope-Misconfig-Scanner.git
cd OAuth-Scope-Misconfig-Scanner
pip install -r requirements.txt
python src/oauth_auditor.py --config oauth_apps.json
```

Python 3.9 or newer. Set OPENAI_API_KEY only if you accept the prompt behaviour above. Never put real client secrets in the config.

## Least privilege workflow that matters

1. Inventory grants, not requests: client, provider, granted scopes, token lifetime, refresh behaviour, last used date. Delete dormant broad grants first.
2. Map each scope to the API calls that need it using the provider catalogue, and take narrow alternatives where they exist.
3. Split delete, export, payment, credential, and admin actions into their own scopes.
4. Ask incrementally: minimum at sign in, more when the feature is first used, plain consent copy.
5. Bind tokens to one audience, short access token lifetime, rotating refresh tokens, narrow scope on renewal.
6. Measure exercised scopes over thirty days and remove unused ones.
7. Security review, not just user consent, for admin, mailbox, full drive, workflow, and directory scopes.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Probes on 2026-12-27 verified narrow scope false alarms, broad scope misses across providers, string scope lists flagging nothing, malformed config crashes, findings exiting zero, planted text reaching the model prompt verbatim, and invalid model replies accepted without schema checks.

## Limitations

- Five substring rules, no provider catalogue, no exact matching, no severity
- Purpose is self declared and unverified, no usage evidence
- Model reply unvalidated, failures share the verdict field
- String scope lists flag nothing, malformed shapes crash, empty inventory succeeds
- Findings exit zero, banners before JSON, no grant context

## Contributing

See CONTRIBUTING.md. A provider catalogue with exact matching comes before new rules. Synthetic configs only, never real client secrets or tokens.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/

import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

DANGEROUS_SCOPES = [
    "https://mail.google.com/",
    "repo",
    "admin:org",
    "user:email",
    "directory.readwrite.all"
]

def load_config(filepath: str) -> dict:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading config: {e}")
        sys.exit(1)

def rule_based_check(scopes: list) -> list:
    flags = []
    for scope in scopes:
        if any(ds in scope.lower() for ds in DANGEROUS_SCOPES):
            flags.append(scope)
    return flags

def ai_contextual_audit(app_name: str, app_desc: str, scopes: list) -> dict:
    if not openai:
        return {"error": "OpenAI not installed."}
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"error": "OPENAI_API_KEY not set."}

    openai.api_key = api_key
    
    prompt = f"""You are an IAM Security Auditor. Review the following OAuth application request.
App Name: {app_name}
App Purpose: {app_desc}
Requested Scopes: {', '.join(scopes)}

Does the stated purpose justify the requested scopes? Are there any over-privileged or unnecessary scopes requested? Provide a JSON response with:
- "is_over_privileged": boolean
- "risk_level": "LOW", "MEDIUM", "HIGH"
- "explanation": A brief 2-sentence explanation.
"""
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a cloud security expert analyzing OAuth scopes."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" },
            max_tokens=150
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        return {"error": str(e)}

def main():
    parser = argparse.ArgumentParser(description="AI OAuth Config Auditor")
    parser.add_argument("--config", type=str, required=True, help="Path to OAuth apps JSON config")
    args = parser.parse_args()

    config_data = load_config(args.config)
    results = []

    print("[*] Auditing OAuth configurations...\n")
    
    for app in config_data.get('apps', []):
        app_name = app.get('name', 'Unknown App')
        app_desc = app.get('description', 'No description provided.')
        scopes = app.get('scopes', [])
        
        print(f"Analyzing {app_name}...")
        
        # Rule check
        dangerous = rule_based_check(scopes)
        
        # AI check
        ai_audit = ai_contextual_audit(app_name, app_desc, scopes)
        
        results.append({
            "app_name": app_name,
            "rule_flags": dangerous,
            "ai_audit": ai_audit
        })

    print("\n--- OAuth Audit Report ---")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()

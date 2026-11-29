# ChatGPT Actions integration

This integration exposes the BugHunter methodology library and its existing deterministic scope validator to a custom GPT. It is intentionally read-only: it does not run recon, scans, exploit attempts, shell commands, or Burp actions.

## Run locally

Requires Python 3.9+.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r integrations/chatgpt_action/requirements.txt
```

Set a long random token in the server environment. Never commit it or paste it into a public chat.

PowerShell:
```powershell
$env:BUGHUNTER_ACTION_TOKEN = "replace-with-a-long-random-secret"
uvicorn integrations.chatgpt_action.server:app --host 127.0.0.1 --port 8787
```

Linux/macOS:
```bash
export BUGHUNTER_ACTION_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
uvicorn integrations.chatgpt_action.server:app --host 127.0.0.1 --port 8787
```

For ChatGPT to call it, deploy this service to a publicly reachable HTTPS host. Do not expose the local development server directly to the internet. Set `BUGHUNTER_ACTION_TOKEN` as a deployment secret.

## Connect a custom GPT

1. In ChatGPT, open GPT creation/editing in a workspace that supports custom GPTs and Actions.
2. Add an Action and import `integrations/chatgpt_action/openapi.yaml`.
3. Replace the placeholder server URL with your deployed HTTPS URL.
4. Select API-key authentication using Bearer authorization and enter the same server token as a secret.
5. Save and test `healthCheck`, `listBugHunterSkills`, `readBugHunterSkill`, and `checkEngagementScope`.

The OpenAPI file is a starting schema. The deployment URL must be real before ChatGPT can call it.

## Operating rules

- Ask the user to provide the engagement's written authorization and exact scope before planning any active testing.
- Call `checkEngagementScope` before discussing any target-specific testing plan.
- Never treat a positive scope match as proof of permission; confirm the current written authorization separately.
- Respect deny rules. Anything not explicitly in scope is out of scope.
- Do not use the read-only Action API to imply that scans or exploitation have been performed.

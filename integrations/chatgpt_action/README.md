# ChatGPT Actions integration

This integration exposes the BugHunter methodology library and its existing deterministic scope validator to a custom GPT. It is intentionally read-only: it does not run recon, scans, exploit attempts, shell commands, or Burp actions.

## Production API

The production API base URL is:

```text
https://cyberspase-bughunter.vercel.app
```

- `GET /health` is public and returns service health only.
- `GET /skills`, `GET /skills/{skill_id}`, and `POST /scope/check` require a bearer token.
- The production bearer token is stored as the sensitive Vercel environment variable `BUGHUNTER_ACTION_TOKEN`. Do not commit it, paste it into source files, or place it in public documentation.
- The API uses default-deny scope matching. A positive match is not proof of written authorization.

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

1. Open GPT creation/editing in an account or workspace that supports custom GPT Actions.
2. Add an Action and import `integrations/chatgpt_action/openapi.yaml` from this repository.
3. Confirm the schema server is `https://cyberspase-bughunter.vercel.app`.
4. Select API-key authentication using Bearer authorization. Enter the production bearer token from your secure credential store; never paste it into a prompt or source file.
5. Save and test `healthCheck`, `listBugHunterSkills`, `readBugHunterSkill`, and `checkEngagementScope`.

The API is deployed independently of the ChatGPT client. A successful deployment does not automatically create or publish a custom GPT.

## Operating rules

- Ask the user to provide the engagement's written authorization and exact scope before planning any active testing.
- Call `checkEngagementScope` before discussing any target-specific testing plan.
- Never treat a positive scope match as proof of permission; confirm the current written authorization separately.
- Respect deny rules. Anything not explicitly in scope is out of scope.
- Do not use the read-only Action API to imply that scans or exploitation have been performed.

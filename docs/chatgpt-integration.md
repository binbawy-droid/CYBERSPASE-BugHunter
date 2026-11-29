# ChatGPT integration

CYBERSPASE BugHunter supports two OpenAI-oriented paths:

1. **ChatGPT GPT Actions** — a hosted, authenticated, read-only API for looking up methodology skills and checking explicit engagement scope. See [the Action API guide](../integrations/chatgpt_action/README.md).
2. **OpenAI Codex CLI** — the repository's Agent Skills can be installed into `~/.agents/skills/` using the existing cross-harness installer. This provides coding-agent workflow integration; it is not the same thing as a ChatGPT GPT Action.

The original engagement engine currently dispatches through the Claude CLI. Do not assume that installing skills into Codex changes that engine's LLM provider. A separate provider adapter is needed before the autonomous engine can run through an OpenAI model.

All use must remain within assets covered by current written authorization. Scope validation is default-deny and does not itself establish permission.

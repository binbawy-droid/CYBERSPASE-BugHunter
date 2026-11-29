![claude-bughunter banner](assets/banner-v2.svg)

# CYBERSPASE BugHunter

> An authorized security-research skill bundle adapted from Claude-BugHunter · **85 skills** · 16 slash commands · **681 disclosed-report patterns** across 24 core vulnerability classes · enterprise identity and infrastructure attack matrices · engagement scaffolding · Burp MCP integration.

Built by [Sachin Sharma](https://www.linkedin.com/in/sachinsharma8080/) — Bug Hunting & GenAI Security Research. This fork adds ChatGPT Actions and OpenAI Codex integration while retaining upstream attribution and licensing.

See the original project documentation below for the underlying skill catalog, methodology, and workflows.

## ChatGPT and OpenAI integration

This fork adds an authenticated **ChatGPT GPT Actions API** for methodology lookup and deterministic engagement-scope checks. It is read-only: it does not run scans, exploit targets, or execute shell commands.

- [ChatGPT Actions setup guide](integrations/chatgpt_action/README.md)
- [OpenAPI schema](integrations/chatgpt_action/openapi.yaml)
- [Integration architecture](docs/chatgpt-integration.md)

The existing Agent Skills can also be installed for **OpenAI Codex CLI** using the repository's `--agents` installer option. The autonomous engagement engine still uses its original Claude CLI dispatch; an OpenAI provider adapter is a separate future implementation.

---

The original upstream README and documentation are preserved in the remaining project files. Refer to [INSTALL.md](INSTALL.md), [USAGE.md](USAGE.md), [docs/skills.md](docs/skills.md), [SECURITY.md](SECURITY.md), [LICENSE](LICENSE), [LICENSE-CONTENT](LICENSE-CONTENT), and [NOTICE](NOTICE).

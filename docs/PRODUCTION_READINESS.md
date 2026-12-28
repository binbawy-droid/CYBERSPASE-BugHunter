# CYBERSPASE BugHunter production readiness

This fork adapts an upstream security-research project. Preserve upstream license, notices and attribution. All testing must remain within explicitly authorized scopes.

## Release gates
- [ ] Python package installs and the test suite passes on supported Python versions.
- [ ] CLI/API input validation, authentication and safe error handling are tested.
- [ ] Recon and scan functions enforce explicit scope allowlists and safe rate limits.
- [ ] No default broad internet scanning; targets require written authorization and scope confirmation.
- [ ] Findings are evidence-backed, deduplicated and redact secrets/PII.
- [ ] Generated reports distinguish confirmed findings from hypotheses.
- [ ] API endpoints are authenticated before public exposure.
- [ ] Dependencies, supply-chain provenance, licenses and security advisories are reviewed.
- [ ] Audit logs, data retention, deletion and incident response are documented.
- [ ] Release packaging, installation and rollback are tested.

CI must run unit tests only. It must not execute scans against third-party targets.
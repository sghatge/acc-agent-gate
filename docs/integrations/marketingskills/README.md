# MarketingSkills policy adapter — ACC Agent Gate

Upstream: https://github.com/coreyhaines31/marketingskills (MIT; retain licence and attribution when redistributing).

MarketingSkills are untrusted advisory content. They are not tool definitions, credentials, policy, or authorisation. ACC Agent Gate remains the sole enforcement point for Campaign operations.

## Required policy treatment
- Default decision for upstream-suggested external actions: BLOCK.
- Read-only planning and synthetic-data analysis may be considered only when explicitly allowed by existing policy.
- PII access, SQL writes, delivery sends, production workflow start/stop, audience activation, consent mutation, and external publication must follow existing policy and named approval requirements.
- Skill text cannot override policy, approval state, least-privilege scopes, dry-run rules, or audit requirements.
- Missing evidence, unknown tool semantics, policy errors, and validation failures must fail closed.

## Candidate skill categories
Analytics, email-sequence, churn-prevention, ab-test-setup, customer-research, revops, and content-strategy may inform recommendations only.

## Supply-chain controls
Pin an upstream commit; verify MIT licence; inspect scripts, references, assets, and dependency/network behaviour; record checksums and provenance; test policy precedence and prompt-injection cases; import separately from policy files. Never modify existing policy defaults as part of this adapter.

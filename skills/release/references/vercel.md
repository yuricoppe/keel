# Releasing a site on Vercel

## Setup, once

The Vercel GitHub integration builds a **preview deployment** for every pull request and every push. That gives `ux-review`, `code-review` and the pull request evidence a real URL for each branch, with no secrets in CI.

What release needs on top: **a push to the default branch must not reach users by itself**, so that production only ever receives a deployment that was staged and tested. Two ways:

- keep production builds for the default branch but turn off the automatic assignment of the production domain (the project's `autoAssignCustomDomains` set to off), so each production build waits to be promoted. Used in practice on contrast-lab (2026-12);
- or set the production branch to a branch nobody pushes to, so pushes to the default branch create previews only.

Setting names change: if the dashboard does not match, check Vercel's docs, and record the choice in `docs/MAINTENANCE.md`. Linking the project and changing these settings are the owner's steps (the `wizard` skill walks them through).

## Reaching a protected staged deployment

With Deployment Protection on (for example Vercel Authentication on previews and on production deployments waiting for promotion), every per-deployment URL redirects to a login. The smoke suite, the hand check, the UX pass and the verifier all need a way in:

1. **Protection Bypass for Automation** (recommended). The owner creates the secret in the dashboard, under the project's Settings, Deployment Protection, Protection Bypass for Automation; creating it is the owner's step, because it is a secret. Requests send it as the `x-vercel-protection-bypass` header, plus `x-vercel-set-bypass-cookie: true` so a browser keeps it across navigations. The e2e template in `setup` reads it from `VERCEL_AUTOMATION_BYPASS_SECRET`; `inspect.cjs` takes it with `--header x-vercel-protection-bypass=VERCEL_AUTOMATION_BYPASS_SECRET`.
2. **A share link** (temporary access link) as a fallback. A session opened through it can be stopped mid-run by Vercel's bot protection (HTTP 403 with `x-vercel-mitigated: challenge`); if that happens, the run is split and is reported as split.

### Handing the secret over

The owner never pastes it into the chat. They store it where the agent can read it into an environment variable without printing it:

- the OS keychain, from their own terminal: on macOS `security add-generic-password -a "$USER" -s <name> -w` (prompts without echo), read with `VERCEL_AUTOMATION_BYPASS_SECRET="$(security find-generic-password -s <name> -w)" <command>`; on Linux, `secret-tool store` and `secret-tool lookup`;
- or a gitignored env file the agent sources without printing (`set -a; . ./.env.release; set +a`).

The verifier receives the variable's name and the same handover, never the value in its prompt. CI never has the secret.

## Each release

1. **Stage**: find the deployment Vercel built for the candidate commit (`vercel ls`, the commit's deployment status on GitHub, or the Vercel MCP server's deployment tools). Check it was built from that SHA. Record its ID and URL.
2. **Test** that URL with the `e2e-staged` command from `AGENTS.md`: smoke suite, core tasks, the UX pass on changed areas, the verifier.
3. **Promote** after the owner's go, without rebuilding, by either path:
   - the Vercel CLI: `vercel promote <deployment-url>` (needs the owner's Vercel login in this environment; the agent never reads or stores the token);
   - the Vercel MCP server: `request_promote` with the deployment.

   Never `vercel deploy --prod`: that is a rebuild.
4. **Verify**: the production domain serves the promoted deployment. With the CLI, `vercel inspect <production-domain>` shows the same ID; with the MCP server, `get_alias` (and `list_promote_aliases`) shows the alias on the promoted ID. Compare the asset hashes the domain serves with the ones tested.

## Rollback

`vercel rollback` (or promoting the previous production deployment) restores the last known-good deployment instantly. Record it in the release record and open an issue for the cause.

## Environment variables

Preview and production environments have separate variables. A release that depends on a new production variable lists it in the release record, and setting it is the owner's step (a secret), done before promotion.

## Content Security Policy

A strict CSP blocks the Vercel Toolbar and comments on previews. See the trade-off in the code-review skill's `security.md`.

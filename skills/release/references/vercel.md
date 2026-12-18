# Releasing a site on Vercel

## Setup, once

The Vercel GitHub integration builds a **preview deployment** for every pull request and every push. That gives `ux-review`, `code-review` and the pull request evidence a real URL for each branch, with no secrets in CI.

What release needs on top: **a push to the default branch must not reach users by itself**, so that production only ever receives a deployment that was staged and tested. Vercel offers ways to get there; which one fits depends on the plan and on Vercel's current settings, so check Vercel's documentation for the current option names before applying (the `wizard` skill walks the owner through it). The two usual approaches:

- set the project's production branch to a branch that nobody pushes to, so pushes to the default branch create preview deployments only; or
- keep production deployments for the default branch but turn off automatic assignment of the production domain, so a new production build waits to be promoted.

Not verified here: the exact names of these settings at the time you read this. Confirm them in Vercel's docs or dashboard, and record the choice in `docs/MAINTENANCE.md`.

## Each release

1. **Stage**: find the deployment Vercel built for the candidate commit (`vercel ls`, or the commit's deployment status on GitHub). Check it was built from that SHA. Record its ID and URL.
2. **Test** that URL: smoke suite, core tasks, ux-review on changed areas, the verifier.
3. **Promote** after the owner's go: `vercel promote <deployment-url>` (needs a Vercel token in the owner's environment; the agent never reads or stores it). No `vercel deploy --prod`: that is a rebuild.
4. **Verify**: the production domain serves the promoted deployment (`vercel inspect <production-domain>` shows the same ID).

## Rollback

`vercel rollback` (or promoting the previous production deployment) restores the last known-good deployment instantly. Record it in the release record and open an issue for the cause.

## Environment variables

Preview and production environments have separate variables. A release that depends on a new production variable lists it in the release record, and setting it is the owner's step (a secret), done before promotion.

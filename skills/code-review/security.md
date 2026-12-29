# Security checklist

For the Security axis. Each area: what to look for in the diff. Report what an attacker could do with each finding, not only the rule it breaks. Areas that do not apply to the diff are listed as such.

## Secrets and personal data

- Keys, tokens, passwords, connection strings or private URLs in code, config, fixtures, test snapshots, logs, screenshots or comments.
- Personal data in fixtures, logs or error messages (emails, names, addresses, payment details).
- Secrets read on the client side, or shipped in a frontend bundle through a public environment variable prefix.
- `.env` files or credential files added to the repository.

## Untrusted input

- Every value that crosses a trust boundary (request body, query, headers, cookies, uploaded files, URL params, messages, data from third-party APIs, content from other users) is validated for type, size and format before use.
- Injection: queries built by string concatenation (SQL, NoSQL, shell, LDAP), HTML built from user content without escaping, `dangerouslySetInnerHTML` or equivalents, user content in `eval`, templates or regexes.
- Path traversal: file paths built from input without resolving and confining them to an allowed root; symlinks followed out of it.
- Server-side request forgery: URLs from input fetched by the server without an allow-list.
- Parsers and decoders on untrusted bytes: limits on size, depth and count; no crash or hang on damaged input.
- Open redirects: redirect targets from input without an allow-list.

## Authentication and authorization

- Every new route, action or query checks that the caller may do this to this resource (object-level checks, not only "is logged in").
- Authorization decided on the server, never only by hiding a button.
- Session and token handling: expiry, rotation, secure and httpOnly cookies, CSRF protection on state-changing requests where cookies authenticate.
- Rate limits on authentication, password reset, and anything that sends email or costs money.

## Data exposure

- Responses return only the fields the client needs; no internal IDs, hashes or other users' data by accident.
- Error messages and logs do not reveal stack traces, queries or secrets to users.
- Caching headers on responses with private data.

## Dependencies and supply chain

- New dependencies: maintained, widely used, a permissive licence, no install scripts that do more than build. Name each new dependency's licence in the finding list.
- Lockfile changes match the manifest changes; no unexpected new transitive packages from a small change.
- Versions with known advisories (check the advisory database the ecosystem uses: `npm audit`, `cargo audit` when available; say if you could not run it).

## CI and release

- Workflows triggered by `pull_request_target` or `workflow_run` that check out or run a pull request's code: a fork could run code with secrets.
- Untrusted text (issue titles, branch names, PR bodies) interpolated into `run:` steps with `${{ }}`: script injection. Pass it through an environment variable instead.
- `permissions:` wider than needed; a write token where read suffices.
- Third-party actions not pinned to a commit SHA.
- Release and deploy steps that rebuild instead of promoting the tested artifact.

## Client-side

- Content Security Policy and other security headers not weakened.
- Third-party scripts added to pages.
- `target="_blank"` links to untrusted URLs without `rel="noopener"`.
- Sensitive data in `localStorage` or in URLs.

## Trade-offs to name, not to decide silently

- **A strict Content Security Policy against a host's preview tooling.** `default-src 'self'` is right for production, and it blocks preview toolbars and comment overlays some hosts inject (the Vercel Toolbar, for one). Name the trade-off in the finding and the two ways out: a CSP header scoped to production only, or a strict CSP everywhere and no toolbar on previews. The owner picks.

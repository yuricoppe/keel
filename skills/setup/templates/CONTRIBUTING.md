# {Contributing to <project>}

Write this file in the docs language. The sections and their order are fixed; the wording is the project's.

## {Before you start}

- Search open and closed issues and pull requests for the same work. If it exists, comment there instead of opening a new one.
- Claim an issue with a comment ("Working on this.") before writing code. A claim with no visible progress (a draft pull request, a pushed commit, an update) expires after 24 hours. To take over a claim with an open pull request, ask its author on the issue first and wait 24 hours for an answer. Credit work you build on with `Co-authored-by`.
- If you stop or get stuck, say so on the issue.

## {How work is organised}

- Ideas live in `docs/IDEAS.md`; the order of work in `docs/ROADMAP.md`; each slice is an issue with acceptance criteria.
- The project's language is in `GLOSSARY.md`. Use its terms in code, commits and interface copy.
- Docs are written in {docs language}. Issues, pull requests, commits and code are in English.

## {Pull requests}

- One issue per pull request, and nothing it does not need. Moving code and changing behaviour go in separate pull requests.
- A bug fix comes with a test that fails without it.
- Interface changes meet WCAG 2.2 AA and build every state the spec lists. Include before and after screenshots from the preview deployment.
- Fill in the pull request template, including what you ran and what you did not.
- Do not change CI workflows in a feature or fix pull request.

## {When two pull requests fix the same thing}

The one that is better on at least one of these and worse on none stays; the other closes with a link and a reason. On a tie, the earlier valid claim wins; otherwise the maintainer decides.

1. Does it fix only where the problem is?
2. Does it handle the case the way the neighbouring code does?
3. Does it cover every point of the issue and every way a user reaches it, with a test for each?
4. Does it update the docs that describe the behaviour?

## {Using AI agents}

You may use agents. You are accountable for everything your agent opens or comments. Agents follow `AGENTS.md`.

## {Security}

Report vulnerabilities privately, as `SECURITY.md` explains. Never in a public issue.

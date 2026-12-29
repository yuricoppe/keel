## This repository

{One or two sentences: what the product is and for whom. Glossary terms spelled as in GLOSSARY.md, with an initial capital.}

- Docs language: {pt-BR}
- Interface language: {pt-BR}
- Weight: {light | standard | full} (see the docs-conventions skill)
- Decision mode: {ask | assume} (see `docs/OPEN-QUESTIONS.md`)
- Issue tracker: {GitHub Issues at <owner>/<repo> | local markdown under .scratch/<feature>/issues/}
- Design source: {Figma file <url> | handoffs under docs/ux/handoffs/ | none}
- Public contributions: {yes | no}
- Deploy: {Vercel project <name>, preview per pull request, production by promoting a tested deployment | none yet}

Commands (run the ones that cover what you changed). A command that does not exist yet stays in the block as `# {name}: missing until {the slice or ADR that adds it}`:

```sh
{install}        # e.g. pnpm install
{dev}            # e.g. pnpm dev
{typecheck}      # e.g. pnpm typecheck
{lint}           # e.g. pnpm lint
{test}           # e.g. pnpm test
{e2e}            # e.g. pnpm e2e   (Playwright; builds and serves locally)
{e2e-staged}     # e.g. E2E_BASE_URL=<deployment url> pnpm e2e   (no local server; sends the protection bypass if set)
{build}          # e.g. pnpm build
{tokens}         # e.g. pnpm tokens   (regenerates the token file from the design export)
```

Layout:

- {top-level folders and what lives in each}
- Generated files, never edited by hand: {token file path, other generated files}

Conventions:

- {only what an agent cannot find by reading config files: unwritten conventions, the reason behind a choice, gotchas}

Docs: `docs/README.md` (index and which source wins when two disagree), `GLOSSARY.md`, `docs/adr/`, `docs/ux/`, `docs/ROADMAP.md`.

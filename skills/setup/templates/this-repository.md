## This repository

{One or two sentences: what the product is and for whom. Glossary terms in capitals.}

- Docs language: {pt-BR}
- Decision mode: {ask | assume} (see `docs/OPEN-QUESTIONS.md`)
- Issue tracker: {GitHub Issues at <owner>/<repo> | local markdown under .scratch/<feature>/issues/}
- Design source: {Figma file <url> | handoffs under docs/ux/handoffs/ | none}
- Public contributions: {yes | no}
- Deploy: {Vercel project <name>, preview per pull request, production by promoting a tested deployment | none yet}

Commands (run the ones that cover what you changed):

```sh
{install}        # e.g. pnpm install
{dev}            # e.g. pnpm dev
{typecheck}      # e.g. pnpm typecheck
{lint}           # e.g. pnpm lint
{test}           # e.g. pnpm test
{e2e}            # e.g. pnpm e2e   (Playwright; needs a running build)
{build}          # e.g. pnpm build
{tokens}         # e.g. pnpm tokens   (regenerates the token file from the design export)
```

Layout:

- {top-level folders and what lives in each}
- Generated files, never edited by hand: {token file path, other generated files}

Conventions:

- {only what an agent cannot find by reading config files: unwritten conventions, the reason behind a choice, gotchas}

Docs: `docs/README.md` (index and which source wins when two disagree), `GLOSSARY.md`, `docs/adr/`, `docs/ux/`, `docs/ROADMAP.md`.

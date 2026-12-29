---
name: research
description: Investigate a question against primary sources in the background and write the findings as a sourced Markdown file in docs/research, including competitor teardowns. Use when the user wants a topic, library, API, platform rule or competitor researched, facts gathered before a decision, or reading delegated to a background agent.
---

# Research

Adapted from mattpocock/skills `research` (MIT), with the format of the owner's own research docs.

Start a **background agent** with a fresh context window to do the reading, so the conversation keeps going while it works. Give it a self-contained brief; it has none of this conversation.

## The brief

1. **The decision** this research serves, in one sentence. Research gathers facts for a decision; it does not make it.
2. **The questions**, numbered, each narrow enough to answer with sourced facts.
3. **Where to save**: `docs/research/<slug>.md` in the repository (slug in the docs language). Outside a repository, return the document as the agent's final answer instead.
4. **The format**: paste the template and rules from the docs-conventions skill's `references/research.md` into the brief in full. Call the Skill tool with "keel:docs-conventions" to get them; the subagent cannot.
5. **Docs language** from `AGENTS.md`.
6. **The rules that matter most**, restated:
   - Primary sources: official docs, source code, specifications, first-party APIs, the product itself. Follow every claim to the source that owns it.
   - One claim, one source. A claim that cannot be confirmed goes under "Não verificado".
   - Date every fact that can change (versions, prices, fees, policies, activity).
   - Say how each source was read when it was not read directly, and declare access limits.
   - Do not install or run anything without saying exactly what and where in the document.
   - Quote at most a few words from any source; paraphrase the rest.

## Competitor teardown

When the question is how another product solves a job, add to the brief:

- the screens or flow to study, **in the order the user meets them** (confirm the order with the owner before starting if it is not clear);
- this project's `docs/ux/personas.md` and `docs/ux/jobs.md` (paste the relevant parts), so opportunities tie to real personas and jobs; if they are still pending markers, say so, and have the doc label its persona and job names as provisional;
- the teardown sections from `references/research.md`;
- the clean-room rule: describe behaviour in your own words, copy no text, assets or code from the other product.

## When it reports back

Read the file. Check that every claim has a source and that the "Não verificado" list is honest. Then:

- add any opportunity or idea it surfaced to `docs/IDEAS.md` with this research doc as origin;
- tell the owner, in two or three sentences, what the facts mean for the decision, and link the file;
- unblock the grilling questions that were waiting for it.

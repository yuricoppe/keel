---
name: domain-modeling
description: Build and sharpen a project's language and record its hard decisions. Use when terms are fuzzy or overloaded, when writing or editing GLOSSARY.md, or when recording or editing an ADR.
---

# Domain modeling

Adapted from mattpocock/skills `domain-modeling` (MIT).

Actively build the project's language as you design: challenge terms, invent edge-case scenarios, and write the glossary and the decisions down the moment they crystallise. Merely *reading* `GLOSSARY.md` for vocabulary is not this skill; this skill is for when the model is changing.

Call the Skill tool with "keel:docs-conventions" for the formats: `references/glossary.md` and `references/adr.md` there are the only source. Write in the docs language from `AGENTS.md`.

## During the session

### Challenge against the glossary

When the owner uses a term that conflicts with `GLOSSARY.md`, say so at once: "The glossary defines Release as X, but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When a term is vague or overloaded, propose one canonical word: "You say 'account': the Artist, the Fan, or the login? Those are different things."

### Names on screen are terms

A name the user sees (a panel, a mode, a button that names a concept) is a glossary term. The interface, the code and the docs use the same word. When a screen label and a code name disagree, that is a finding to resolve, not two synonyms.

### Discuss concrete scenarios

Stress-test relationships with specific, awkward scenarios that force the owner to be precise about where one concept ends and another begins.

### Cross-reference with code

When the owner states how something works, check whether the code agrees. Surface contradictions: "The code cancels whole Orders, but you just said partial cancellation is possible. Which is right?"

### Update GLOSSARY.md inline

When a term is resolved, write it into `GLOSSARY.md` there and then. Do not batch.

### Offer ADRs sparingly

Offer an ADR only when the decision is hard to reverse, surprising without context, and the result of a real trade-off (all three). Product and UX decisions qualify as often as technical ones. Who decided and when goes in the ADR's first paragraph.

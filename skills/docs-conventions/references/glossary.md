# GLOSSARY.md

Adapted from mattpocock/skills `domain-modeling/GLOSSARY-FORMAT.md` (MIT).

The project's language: one name per thing, used in code, commits, docs and the interface copy where the user sees it. It lives at the repo root.

## Template

```md
# {Project name}

{One or two sentences: what the project is and for whom.}

## Language

**Release**:
{One or two sentences saying what it IS, not what it does.}
_Avoid_: album, drop

**Artist**:
A person or group that publishes a **Release**.
_Avoid_: creator, seller, user
```

## Rules

- **Opinionated.** When several words exist for one concept, pick one and list the others under `_Avoid_`.
- **Tight.** One or two sentences per term.
- **Bold other glossary terms** inside a definition and let the sentence say how they relate.
- **Only project-specific terms.** General programming concepts (timeout, cache) do not belong.
- **UI names count.** A name the user sees on screen (a panel, a mode, a button that names a concept) is a term. The interface uses the glossary name, so documentation, code and screen agree.
- **No implementation detail.** The glossary is not a spec or a scratch pad.
- **Group under subheadings** when clusters emerge.
- Write terms in the language the product uses on screen; write definitions in the docs language.

## Several contexts

If the repo has more than one bounded context, `GLOSSARY-MAP.md` at the root lists each context, where its `GLOSSARY.md` lives and how the contexts relate. Almost every repo has one context.

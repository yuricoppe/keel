# CHANGELOG.md

What each released version changed, written for the people who use the product. Newest first. Versions follow semantic versioning and a number is never reused.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Changelog

## [1.2.0] - YYYY-MM-DD

### Novo
- {What the user can now do.} (#PR)

### Mudou
- {Behaviour that changed.} (#PR)

### Corrigido
- {What was broken, as the user saw it.} (#PR)

### Removido
- {What is gone, and what to use instead.} (#PR)
```

## Rules

- One line per change, in the user's words, linking the PR.
- A breaking change starts its line with **Quebra:** and says what the user must do.
- Unreleased changes are not listed: `release` writes the section from the merged PRs when the version is cut.

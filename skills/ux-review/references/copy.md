# Lens 4: microcopy

Clarity, cognitive load, tone and inclusion of the words on screen, judged against the project's `docs/ux/voice.md` and `GLOSSARY.md`. Quote the exact text on screen in every finding.

## What to look for

- **What works**: one or two places where the words carry the task well. They show the lens was applied, not skipped.
- **Confusion**: jargon, internal names, ambiguity, passive voice that hides who acts, walls of text, two names for one thing (check the glossary).
- **Buttons and links that stand alone**: each label makes sense out of context, because screen-reader users often navigate by a list of links and buttons. Three "Learn more" links on one page fail; "Learn more about shipping fees" passes. Verbs name the result ("Publish release", not "OK").
- **Error prevention**: instructions, formats and limits appear before the person can get them wrong, not only in the error.
- **Errors**: say what happened and what to do next, in the person's words, without blame. Never only a code.
- **Empty states**: say why it is empty and what to do, and tell "nothing yet" apart from "nothing matches".
- **Inclusion**: neutral and inclusive language; no idioms that do not translate; reading level suited to the personas.
- **Consistency with the voice**: tone, person (you or we), capitalisation, punctuation, numbers and dates as `voice.md` sets them.

## Rewrites

For the two or three findings that matter most, give a rewrite in the form **Before → After**, with one line on why the new version is clearer, kinder or more useful to the persona. Rewrites follow `voice.md`; when `voice.md` has a pending marker for the case, the rewrite is a proposal and goes to `docs/OPEN-QUESTIONS.md` too.

## Severity

- **high**: words that make a person do the wrong thing on a core task, or that hide a cost, a consequence or a destructive action.
- **medium**: words that slow the task or need a second read.
- **low**: tone, consistency and polish.

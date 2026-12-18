# docs/research/<slug>.md

One investigation per file. A research doc gathers **facts** so that someone can make a **decision**; it never makes the decision itself.

## Template

```md
# {Title: the subject, not the conclusion}

Pesquisa feita em YYYY-MM-DD. Objetivo: reunir fatos para decidir {the decision this serves}.

## Como ler este documento

- Cada afirmação traz a fonte. Fontes primárias primeiro: documentação oficial, código-fonte, especificações, APIs, o próprio produto.
- **Não verificado** marca o que não foi possível confirmar. Nenhuma suposição aparece como fato.
- {What was not done: "nenhum pacote foi instalado", "nada foi executado", or exactly what was run.}
- Limitações de acesso: {each source that refused or could only be read indirectly, and how it was read instead}.

---

## 1. {Subject}

| Item | Fato | Fonte |
| --- | --- | --- |
| {aspect} | {fact, quoted briefly or paraphrased} | [{short name}]({url}) |

### {Sub-question}

{Prose or bullets, each claim followed by its source.}

---

## Resumo para a decisão

{What the facts above mean for the decision: the options they leave open, the ones they rule out, the risks. No recommendation unless one was asked for; if asked, label it as a recommendation.}

## Não verificado

- {Each open fact and what would verify it.}
```

The example headings are in pt-BR; write them in the docs language.

## Rules

- **Primary sources.** Follow every claim back to the source that owns it. A blog post about an API is a lead, not a source.
- **One claim, one source.** A table row or sentence without a source is either moved to "Não verificado" or cut.
- **Dates matter.** Versions, prices, fees, policies and "last commit" facts carry the date they were read.
- **Say how you read it.** If a page refused automated access and you read it through an API, a cache of a search result or the user's paste, say so on that line.
- **Nothing executed silently.** If you installed or ran something to verify a fact, say what and where.
- **Short quotes only.** Quote at most a few words from any one source; paraphrase the rest.

## Competitor teardown

A teardown is a research doc about how another product solves a job. Add these sections after the facts, and in each table give the trade-off, never only the intent:

| Section | Columns |
|---|---|
| Information architecture: what is asked first, how forms are grouped, what sits behind sign-in, linear vs exploratory navigation | Observação, Ponto positivo, Ponto negativo ou risco |
| Interface patterns: the component and the most likely reason it beat the obvious alternative | Padrão, Ponto positivo, Ponto negativo ou risco |
| Friction: where exactly (screen, step) and what it costs the user | Atrito, Onde, Custo |
| Opportunities: "they do X on screen Y; we can do Z so that {measurable benefit}", each tied to one friction and to this project's personas or jobs | Oportunidade, Atrito de origem, Persona ou job |

Each opportunity also goes to `docs/IDEAS.md` with this research doc as its origin. Screens must be analysed in the order the user meets them: confirm the order before analysing. The teardown describes behaviour in our own words and copies no text, assets or code from the other product.

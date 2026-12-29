# keel

Skills para construir software da ideia ao deploy e à manutenção, com UX e acessibilidade dentro de cada fase. Um plugin do Claude Code.

O `keel` junta três fontes:

- o processo de [mattpocock/skills](https://github.com/mattpocock/skills): entrevista antes de construir, linguagem compartilhada, specs, fatias verticais, TDD e review em eixos separados;
- a disciplina do Craft ([storytold/craft-contrib](https://github.com/storytold/craft-contrib)): regras iguais em todo repositório, testes que precisam justificar a existência, PRs que dizem o que rodou e o que não rodou, release que publica exatamente o que foi testado;
- o que faltava nas duas: descoberta, fundamentos de UX, fluxos como máquina de estados, matriz de estados, revisão de UX sobre o app rodando, rodadas de UX depois do uso, e design com ou sem Figma.

## Instalação

```bash
claude plugin marketplace add yuricoppe/keel
claude plugin install keel@keel
```

Depois, em cada repositório, rode `/keel:setup` uma vez.

## O fluxo principal

```
/keel:setup  ->  /keel:grill  ->  /keel:to-spec  ->  /keel:to-tickets  ->  /keel:implement #N  ->  /keel:release
                     |                                                          |
                 research, prototype                          tdd, design-to-code, code-review, pr
                                                                                |
                                         /keel:ux-round  <-  o dono usa a build
```

`/keel:guide` explica qual skill usar em cada momento.

## As skills

**Chamadas por você** (conduzem o fluxo):

| Skill | O que faz |
|---|---|
| [setup](skills/setup/SKILL.md) | Configura o repo: regras dos agentes com hash verificado no CI, layout de `docs/`, issues, labels, CI, arquivos de contribuição. |
| [guide](skills/guide/SKILL.md) | Mapa das skills e de quando usar cada uma. |
| [grill](skills/grill/SKILL.md) | Entrevista que afia a ideia e escreve glossário, ADRs, fundamentos de UX, ideias e decisões enquanto acontece. |
| [to-spec](skills/to-spec/SKILL.md) | Transforma a conversa em `docs/specs/<slug>.md`, com a seção de UX e os seams de teste. |
| [to-tickets](skills/to-tickets/SKILL.md) | Corta a spec em fatias verticais, uma issue por fatia, com dependências, e atualiza o roadmap. |
| [design-direction](skills/design-direction/SKILL.md) | Sem Figma: decide a direção visual e de interação em rodadas de perguntas, constrói duas ou três direções em alta fidelidade na tela real e registra a escolhida como origem do design. |
| [implement](skills/implement/SKILL.md) | Constrói uma fatia: verifica e reivindica, TDD, design para código, checks, review em quatro eixos, PR. |
| [release](skills/release/SKILL.md) | Fixa o candidato, testa o artefato exato, coleta sua assinatura e a de um verificador independente, promove sem recompilar. |
| [ux-round](skills/ux-round/SKILL.md) | Depois de você usar uma build: sua evidência mais as cinco lentes de UX, numa rodada datada. |

**Usadas pelo agente** (e por você, se quiser):

| Skill | O que faz |
|---|---|
| [docs-conventions](skills/docs-conventions/SKILL.md) | Fonte única de todos os formatos de documentação e da ordem de autoridade. |
| [grilling](skills/grilling/SKILL.md) | A entrevista em rodadas, de Matt Pocock. |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Como escrever skills e `AGENTS.md`, de Matt Pocock. |
| [research](skills/research/SKILL.md) | Pesquisa em segundo plano com fonte em cada afirmação, inclusive análise de concorrente. |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Glossário e ADRs. |
| [ux-modeling](skills/ux-modeling/SKILL.md) | Fundamentos de UX, fluxos como máquina de estados, matriz de estados, catálogo de casos de borda. |
| [prototype](skills/prototype/SKILL.md) | Protótipo descartável: variantes de UI ou modelo de estado clicável. |
| [tdd](skills/tdd/SKILL.md) | Red-green e a regra de quais testes merecem existir. |
| [design-to-code](skills/design-to-code/SKILL.md) | Do Figma, de um handoff, de um protótipo ou só da spec para componentes e tokens. |
| [codebase-design](skills/codebase-design/SKILL.md) | Módulos profundos e seams, de Matt Pocock. |
| [code-review](skills/code-review/SKILL.md) | Review em quatro eixos separados: Padrões, Spec, UX e Segurança. |
| [ux-review](skills/ux-review/SKILL.md) | Heurísticas, WCAG 2.2 AA, estados, microcopy e ofício (hierarquia, o que esconder, quando aparece, componente certo), com contraste e alvo calculados por script. |
| [journey-review](skills/journey-review/SKILL.md) | O fluxo como mapa interativo de screenshots reais, com desvios, erros e novas tentativas. Baseado em [OffloopHQ/ui-journey-review](https://github.com/OffloopHQ/ui-journey-review). |
| [pr](skills/pr/SKILL.md) | O formato da descrição de PR. |
| [wizard](skills/wizard/SKILL.md) | Script guiado para o que só uma pessoa pode fazer, de Matt Pocock. |

## Próxima onda

`wayfinder`, `implement-spec`, `triage`, `diagnose`, `maintain`, `audit-docs`, `improve-architecture` e `retro` entram quando os projetos piloto precisarem delas.

## Feedback

Uma skill fez algo errado, deixou passar alguma coisa ou poderia ter feito melhor? Abra uma issue com o template [Skill feedback](https://github.com/yuricoppe/keel/issues/new?template=skill-feedback.yml), uma por problema. Para não ter que reconstruir o que aconteceu, peça à própria sessão, no fim do trabalho: "resuma o que deu errado com a skill do keel nesta sessão, em formato de issue de feedback", e cole a resposta.

## Idiomas

O texto das skills é em inglês. A documentação que elas geram em cada projeto usa o idioma definido no `setup` (padrão: pt-BR). Issues, PRs, commits e código ficam em inglês.

## Licença

MIT. Partes adaptadas de [mattpocock/skills](https://github.com/mattpocock/skills) e de [OffloopHQ/ui-journey-review](https://github.com/OffloopHQ/ui-journey-review), também MIT: veja [NOTICE](NOTICE).

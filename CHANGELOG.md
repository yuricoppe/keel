# Changelog

## [0.3.0] - 2026-12-29

Ofício de design e mapa de jornada (#12). O teste é um piloto novo, menor que o contrast-lab.

### Novo
- `design-direction` (`/keel:design-direction #N`): sem Figma, decide a direção visual e de interação em rodadas de perguntas, constrói duas ou três direções em alta fidelidade na tela real, nos estados que importam e dentro do WCAG, e registra a escolhida como origem do design. O `to-tickets` cria o ticket de design que ela fecha.
- **Design de interação na spec**: para cada elemento, a prioridade, quando aparece e o componente, com o porquê.
- **Quinta lente na `ux-review`, ofício**: hierarquia, o que esconder, quando aparece, componente certo, densidade e identidade, a partir de uma referência única (`ux-modeling/references/craft.md`) com uma tabela de escolha de componentes e uma lista de cheiros.
- `journey-review`: o fluxo do `flows.md` como mapa interativo de screenshots reais, com desvios, erros e novas tentativas; captura cada estado com a origem registrada. Usada na rodada de UX, como evidência de PR que muda um fluxo e como registro de design quando não há origem. Baseada em OffloopHQ/ui-journey-review, aceitando produtos com um tema só.

## [0.2.0] - 2026-12-29

Corrige as 58 lacunas encontradas rodando o keel 0.1 de ponta a ponta no contrast-lab (#4 a #10).

### Novo
- **Peso do projeto** (`light`, `standard`, `full`), escolhido no `setup`: decide quantos docs de UX existem, quando há pesquisa, como o review roda e quando o release tem verificador.
- **Review proporcional**: cada eixo só roda quando o diff mexe no que ele avalia; mudança sem código de produção tem revisão própria; o PR diz qual review rodou.
- **Termos do keel** (spec, slice, ticket de preparação, ticket de design) e quais ficam em inglês nos docs em português.
- `setup` numa pasta vazia: cria o repositório, pergunta produto, idioma da interface, licença e prazo de resposta de segurança, e tem formato para "ainda sem código".
- Template de Playwright que testa um deploy pelo endereço (`E2E_BASE_URL`), inclusive protegido.
- `to-tickets` cria tickets de preparação (design, infraestrutura, passos do dono, CI) e tem os comandos de sub-issues e dependências.
- Regra de evidência do PR quando o preview é protegido ou ainda não existe.
- Acesso a deploys protegidos do Vercel no release, com o segredo entregue sem passar pelo chat.

### Mudou
- Toda chamada de skill usa o nome completo (`keel:pr`), para não colidir com outros plugins.
- **Regras do AGENTS.md**: a regra 16 cobre também `dependabot.yml` e checks obrigatórios, com a exceção do PR de `setup`; a regra 17 pede tooltip em controle só com ícone. Rode `/keel:setup` de novo nos repos para receber as regras novas.
- Decisões do dono ficam onde são usadas, marcadas `[dono: data]`; o `OPEN-QUESTIONS.md` só guarda o que não tem outro lugar.
- O review prepara uma build só e serve uma cópia; os eixos não sobem servidores.
- Um bloqueio conta como resolvido quando o código dele está na `main`, mesmo com a issue aberta por evidência.

### Corrigido
- O `inspect.cjs` encontra o Playwright em projetos pnpm e aceita sessão salva e cabeçalho de bypass.

## [0.1.1] - 2026-12-18

### Corrigido
- A versão do plugin agora fica só no `plugin.json`. Antes ela também aparecia no `marketplace.json`, e o Claude Code ignorava essa segunda cópia sem avisar.

## [0.1.0] - 2026-12-17

### Novo
- Primeira onda: `setup`, `guide`, `docs-conventions`, `grilling`, `writing-for-agents`, `grill`, `research`, `domain-modeling`, `ux-modeling`, `prototype`, `to-spec`, `to-tickets`, `implement`, `tdd`, `design-to-code`, `codebase-design`, `code-review`, `ux-review`, `pr`, `release`, `wizard`, `ux-round`.
- `ux-review` substitui `heuristic-audit`, `audit-a11y`, `predict-missing-states`, `edge-case-detector`, `multidisciplinary-ui-audit` e `competitor-reverse-ux` (este último virou um modo de `research`), e `design-to-code` substitui `handoff-design-system`.

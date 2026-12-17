<p align="center"><img src="assets/demo.gif" alt="ARA 1378 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1378 logo" width="120"></p>

# ARA 1378 — Explorador de Folclore

**Descubra conexões e curiosidades entre personagens do folclore — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1378/actions/workflows/ci.yml/badge.svg)

## O que faz

Monta um grafo de conexões a partir de traços e motivos compartilhados, ranqueia personagens centrais, encontra figuras isoladas e pontua a curiosidade de cada personagem.

- Constelação de personagens
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 1378](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1378 demo
./bin/ara1378 explore exemplo/dados.json
./bin/ara1378 grafico assets/grafico.svg
./bin/ara1378 serve   # http://127.0.0.1:13780
make check
```

## Demo determinística

```text
ARA 1378 — Folklore Explorer (demo, 2026-12-17)
- Saci             curiosity  85.0  hub       Southeast · 4 connections
- Iara             curiosity  65.0  hub       Amazon Basin · 3 connections
- Caipora          curiosity  50.0  linked    Northeast · 2 connections
- Curupira         curiosity  50.0  linked    Amazon Basin · 2 connections
- Headless Mule    curiosity  50.0  linked    Southeast · 2 connections
- Boto             curiosity  35.0  linked    Amazon Basin · 1 connections
  Saci — Curupira: forest
  Saci — Caipora: forest
  Saci — Iara: night
  Saci — Headless Mule: night
  Curupira — Caipora: forest, forest guardian
  Iara — Boto: enchanter, river
  Iara — Headless Mule: night
6 characters · 7 connections · mean curiosity 55.8 · 0 isolated · hub Saci
```

## Entrada de exemplo

See [`exemplo/dados.json`](exemplo/dados.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1378","porta":13780}` |
| GET | `/api/demo` | resumo determinístico da demo |
| POST | `/api/explore` | rodar no seu JSON `{"entities":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1:13780`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Mapa local de exploração a partir de traços e motivos que você fornece. Motivos compartilhados sugerem curiosidade, não origem histórica comprovada; confira fontes e saberes das comunidades antes de publicar afirmações.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

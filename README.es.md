<p align="center"><img src="assets/demo.gif" alt="ARA 1378 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1378 logo" width="120"></p>

# ARA 1378 — Explorador de Folclore

**Descubre conexiones y curiosidades entre personajes del folclore — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1378/actions/workflows/ci.yml/badge.svg)

## Qué hace

Arma un grafo de conexiones a partir de rasgos y motivos compartidos, ordena personajes centrales, encuentra figuras aisladas y puntúa la curiosidad de cada personaje.

- Constelación de personajes
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 1378](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1378 demo
./bin/ara1378 explore exemplo/dados.json
./bin/ara1378 grafico assets/grafico.svg
./bin/ara1378 serve   # http://127.0.0.1:13780
make check
```

## Demo determinista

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

## Entrada de ejemplo

See [`exemplo/dados.json`](exemplo/dados.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1378","porta":13780}` |
| GET | `/api/demo` | resumen determinista de la demo |
| POST | `/api/explore` | ejecutar con tu JSON `{"entities":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1:13780`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Mapa local de exploración a partir de rasgos y motivos que aportas. Los motivos compartidos sugieren curiosidad, no origen histórico comprobado; verifica fuentes y saberes de las comunidades antes de publicar afirmaciones.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

<p align="center"><img src="assets/demo.gif" alt="ARA 1358 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1358 logo" width="120"></p>

# ARA 1358 — Explorador de Artesanato

**Um mapa magenta-barro de conexões e curiosidades do artesanato — explorado só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1358/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1358 descobre conexões e curiosidades em dados de artesanato: técnicas, materiais, regiões e etiquetas viram nós de um grafo, ligados quando compartilham uma peça. Ele ordena centros pelo grau, acha o par mais forte, o nó mais raro e a melhor ponte entre categorias.

- Interface magenta-barro de mapa de técnicas, com nós brilhantes
- Trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demonstração determinística offline
- Gráfico de graus gerado pelo próprio código

## Interface

![ARA 1358](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. (Python 3, standard library only)

```bash
./bin/ara1358 demo
./bin/ara1358 explore exemplo/conexoes.json
./bin/ara1358 grafico assets/grafico.svg
./bin/ara1358 serve   # http://127.0.0.1:13580
make check
```

## Demonstração determinística

```text
ARA 1358 — Explorador de Artesanato (demonstração, 2026-12-17)
- signed                 tag        degree 19  weighted 20
- river                  tag        degree 14  weighted 15
- knots                  tag        degree 10  weighted 10
- painting               tag        degree 10  weighted 10
- North                  region     degree  9  weighted 10
- Northeast              region     degree  9  weighted 10
- Southeast              region     degree  9  weighted 10
- ceremony               tag        degree  9  weighted 10
- rare                   tag        degree  9  weighted 10
- wedding                tag        degree  9  weighted 10
- ceramics               technique  degree  8  weighted 10
- fire                   tag        degree  8  weighted 10
strongest pair: North + river (x2)
rarest node: Midwest
bridge node: signed
8 pieces · 32 nodes · 113 connections · avg degree 7.1
```

## Entrada de exemplo

Dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Veja [`exemplo/`](exemplo/)

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1358","porta":13580}` |
| GET | `/api/demo` | exploração de demonstração determinística |
| POST | `/api/explore` | explorar `{"pieces":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Os dados das peças nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

As conexões são coocorrências nos dados que você fornece, não evidência de influência histórica, origem ou autenticidade. Trate curiosidades como perguntas para pesquisar, não conclusões.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

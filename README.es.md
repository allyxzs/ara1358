<p align="center"><img src="assets/demo.gif" alt="ARA 1358 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1358 logo" width="120"></p>

# ARA 1358 — Explorador de Artesanía

**Un mapa magenta-barro de conexiones y curiosidades de la artesanía — explorado solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1358/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1358 descubre conexiones y curiosidades en datos de artesanía: técnicas, materiales, regiones y etiquetas se vuelven nodos de un grafo, unidos cuando comparten una pieza. Ordena centros por grado, halla el par más fuerte, el nodo más raro y el mejor puente entre categorías.

- Interfaz magenta-barro de mapa de técnicas, con nodos brillantes
- Trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demostración determinista sin conexión
- Gráfico de grados generado por el propio código

## Interfaz

![ARA 1358](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. (Python 3, standard library only)

```bash
./bin/ara1358 demo
./bin/ara1358 explore exemplo/conexoes.json
./bin/ara1358 grafico assets/grafico.svg
./bin/ara1358 serve   # http://127.0.0.1:13580
make check
```

## Demostración determinista

```text
ARA 1358 — Explorador de Artesanía (demostración, 2026-12-17)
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

## Entrada de ejemplo

Datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Ver [`exemplo/`](exemplo/)

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1358","porta":13580}` |
| GET | `/api/demo` | exploración de demostración determinista |
| POST | `/api/explore` | explorar `{"pieces":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Corre solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Los datos de tus piezas nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Las conexiones son coocurrencias en los datos que proporcionas, no evidencia de influencia histórica, origen o autenticidad. Trata las curiosidades como preguntas para investigar, no conclusiones.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

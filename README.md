# Testes 3D

Três protótipos 3D realistas que rodam direto no navegador (WebGL2, three.js), sem etapa de build.

| Pasta | O que é |
|---|---|
| [`galpao/`](galpao) | Jogo de tiro em primeira pessoa contra ondas de drones |
| [`parque/`](parque) | Passeio por um parque aquático cheio de banhistas |
| [`praia/`](praia) | Praia no estilo de Santa Catarina, em terceira pessoa |

Em cada pasta, `web/` é o jogo pronto e `build/` são os scripts que geram os modelos, a luz e as texturas.

## Rodar no computador

    python3 -m http.server 8000

Abra `http://localhost:8000` e escolha um dos três.

## Colocar na Vercel

Importe este repositório, escolha o preset **Other** e deixe o comando de build vazio. A página inicial leva aos três. Para publicar só um, use `galpao/web`, `parque/web` ou `praia/web` como Root Directory.

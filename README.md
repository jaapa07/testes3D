# Testes 3D

Quatro protótipos 3D realistas que rodam direto no navegador (WebGL2), sem etapa de build. Os três primeiros usam three.js; o Canhão é WebGL2 puro.

| Pasta | O que é |
|---|---|
| [`galpao/`](galpao) | Jogo de tiro em primeira pessoa contra ondas de soldados fictícios |
| [`parque/`](parque) | Passeio por um parque aquático cheio de banhistas |
| [`praia/`](praia) | Praia no estilo de Santa Catarina, em terceira pessoa |
| [`canhao/`](canhao) | Surfe em onda gigante e jet ski em mar aberto |

Em cada pasta, `web/` é o jogo pronto e `build/` são os scripts que geram os modelos, a luz e as texturas. O Canhão não tem `build/`: é um único arquivo HTML.

## Rodar no computador

    python3 -m http.server 8000

Abra `http://localhost:8000` e escolha um dos quatro.

## Colocar na Vercel

Importe este repositório, escolha o preset **Other** e deixe o comando de build vazio. A página inicial leva aos quatro. Para publicar só um, use `galpao/web`, `parque/web`, `praia/web` ou `canhao/web` como Root Directory.

# Canhão

Surfe em onda gigante e passeio livre de jet ski em mar aberto. Roda no navegador em WebGL2 puro: um único arquivo HTML, sem motor, sem bibliotecas e sem etapa de build.

```
python3 -m http.server -d canhao/web 8000   # http://localhost:8000
```

| Tecla | Ação |
|---|---|
| ← → ou A D | virar (na onda: crista e base; no ar: girar) |
| ↑, W ou Espaço | acelerar |
| ↓ ou S | frear (na onda: esperar o tubo) |
| Enter | no mar aberto, pegar a onda e voltar ao jet ski |
| C, M | câmera, som |
| P ou Esc | pausar |
| R | recomeçar a onda |

No celular os botões aparecem na tela. São dois modos: **Entrar na onda** e **Surfar no mar aberto**, com ilhas, barcos, golfinhos, baleia e boias. A luz é escolhida no menu.

## Como funciona

Tudo está em `web/index.html`, sem minificação:

- **Onda:** seções calculadas ao abrir a página e guardadas numa tabela, usada tanto pela física quanto pelo shader da água.
- **Mar aberto:** 60 ondas de vento somadas a cada quadro em duas texturas. As longas também movem o jet ski, os barcos e as boias. A espuma nasce na crista e fica para trás.
- **Surfista e piloto:** cápsulas fundidas por campo de distância no vertex shader. Rosto, neoprene, colete e capacete são desenhados no fragment shader, e a pose vem de cinemática inversa.
- **Jet ski, prancha, barcos e ilhas:** malhas geradas por código.
- **Som:** todo sintetizado.

Não há `build/`, porque nenhum modelo ou textura vem de fora. A única dependência externa é a fonte Anybody, do Google Fonts. Sem internet, o jogo usa Arial.

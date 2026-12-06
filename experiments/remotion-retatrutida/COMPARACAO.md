# HyperFrames × Remotion — teste com a abertura do Reel de retatrutida

Experimento feito em 06/12/2026 para decidir o stack de vídeo em código da
Obolari Academy. Reconstruí os primeiros **7,8 s** do Reel de retatrutida
(cena `h0` + holograma `H1`) em Remotion, partindo de
`videos/retatrutida/base.css` e `videos/retatrutida/gen.py`.

Saída: `out/opening.mp4` — 1080×1920, 30 fps, 234 frames.

## O que foi reproduzido

Moldura verde-limão, barra do topo, rodapé de aviso, título com entrada
`power3.out`, painel holográfico com abertura em varredura (`scaleY` 0,04 → 1,
`expo.out`), flicker de 5 trechos, scanlines em vaivém, triângulo SVG desenhado
traço a traço com `stroke-dashoffset`, três nós com overshoot `back.out(2.5)`,
pulso aos 4,1 s, legenda palavra a palavra e flash de abertura.

As curvas do GSAP (`power3.out`, `expo.out`, `back.out`) foram reimplementadas
como funções em `src/easing.ts`, não aproximadas por `cubic-bezier` — é mais
fiel, porque `interpolate()` aceita qualquer função.

## Diferenças conhecidas em relação ao original

Nenhuma delas é limitação do Remotion:

- **Sem o vídeo de fundo.** O original tem a selfie do Maxwell em
  `assets/bg.mp4`, que não está no repositório. Daí o miolo vazio entre o
  título e o holograma, e a ausência das sombras de topo/rodapé, que só
  existiam para dar contraste sobre a imagem.
- **Legenda cronometrada à mão.** Na produção, `gen.py` lê `vwords.json`, saído
  da transcrição da narração. Esse arquivo não está no repo.
- **Sem áudio.** O original tem voz, trilha Mixkit 597 e SFX.

## Números medidos

| | HyperFrames (original) | Remotion (este teste) |
|---|---|---|
| Resolução / fps | 1080×1920 · 30 fps | 1080×1920 · 30 fps |
| Duração | 84,5 s | 7,8 s |
| Tempo de render | não medido | **19 s** (≈ 12 fps, 2,4× o tempo real) |
| Bitrate | 4,26 Mbps | 0,98 Mbps |
| Linhas de código | 149 (`gen.py` + `base.css`) | 558 |

**Os dois últimos números enganam se lidos sozinhos:**

- O bitrate do original é maior porque ele tem filmagem real. Fundo chapado
  comprime muito melhor. Não é ganho de eficiência.
- As 149 linhas do HyperFrames geram os **84,5 s inteiros**, com 8 cenas e 10
  hologramas. As 558 do Remotion cobrem **7,8 s**. Mas 128 dessas linhas
  (`brand.ts`, `easing.ts`, `Chrome.tsx`) são reutilizáveis em qualquer vídeo
  da série, e o grosso do resto é comentário. Só o `Holo.tsx` tem 176 linhas de
  código efetivo.

O tempo de render do HyperFrames para o mesmo trecho **não foi medido** — seria
preciso rodar o pipeline original, que depende de assets ausentes. Sem isso,
qualquer comparação de velocidade seria chute.

## Onde cada um ganha, pelo que apareceu neste teste

### HyperFrames

- **Densidade.** `gen.py` gera 8 cenas e 10 hologramas em 114 linhas de Python.
  Para conteúdo repetitivo e gerado a partir de dados (legenda vinda de
  transcrição, listas, cards), isso é imbatível.
- **Já está montado.** Transcrição → palavras → timeline é um fluxo que já
  funciona e já produziu dezenas de Reels.
- **Zero dependência de licença.**

### Remotion

- **Erros aparecem em tempo de compilação.** `tsc` e `eslint` pegaram problemas
  antes de qualquer render. No HyperFrames, `gen.py` monta strings de HTML e
  JavaScript: um seletor errado só aparece no vídeo renderizado.
- **Composição por componentes.** `<Holo>`, `<Node>`, `<Captions>` são
  reutilizáveis e tipados. No HyperFrames são funções que concatenam texto.
- **Studio.** Com `Interactive.Div`, cada camada fica selecionável e editável
  numa linha do tempo visual. HyperFrames não tem equivalente.
- **Tempo é frame, não relógio.** `useCurrentFrame()` é determinístico: o frame
  1.234 é sempre idêntico. Uma timeline GSAP depende de o render pausar e
  avançar corretamente.

### Um achado que vale mais que a lista

Ao portar, encontrei um comportamento do GSAP que eu tinha reproduzido errado:
`repeat: 4` com `yoyo: true` são **cinco** trechos, e como o número é ímpar a
animação termina no valor final, não no inicial. Minha primeira versão deixava
o holograma em opacidade 0,35 pelo resto da cena. Só apareceu porque eu extraí
um frame e olhei.

Isso é um argumento concreto a favor do Remotion: a mesma lógica em
`flickerAt()` é uma função pura, testável, que dá para verificar sem renderizar.

## Veredito honesto

Este teste **não** decide a migração. Ele mostra que o Remotion reproduz o
estilo da marca com fidelidade e tem ferramental mais forte — mas 7,8 s sem
áudio, sem footage e sem transcrição não provam que o pipeline inteiro de 84 s
é melhor nele.

O que decidiria de verdade, se valer o esforço:

1. Portar um Reel **completo**, com voz, trilha, SFX e legenda vinda da
   transcrição.
2. Medir o render dos dois lado a lado, no mesmo conteúdo.
3. Testar o fluxo de Elements do Remotion contra os modelos de
   `.claude/skills/efeitos-virais/`.

Enquanto isso não acontecer, HyperFrames continua sendo o stack que entrega.

## Rodar

```bash
cd experiments/remotion-retatrutida
npm install
npm run dev     # Remotion Studio, em localhost:3000
npx remotion render RetatrutidaOpening out/opening.mp4
```

Em container headless, acrescente ao render:
`--browser-executable=/opt/pw-browsers/chromium --chrome-mode=chrome-for-testing`

## Licença

Remotion é *source-available*, não open source. O Free License cobre indivíduos
(uso comercial incluído) e times de até 3 pessoas — a Obolari está dentro hoje.
Acima disso são US$ 25/mês por pessoa que produz vídeo. Renderização
automatizada em volume cai noutra faixa: US$ 0,01 por render, mínimo de
US$ 100/mês. Esse segundo gatilho é o que pegaria uma esteira automatizada de
Reels.

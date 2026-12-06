# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Público de língua portuguesa (pt-BR) que busca superar dependência de
pornografia. O contexto de uso é privado e marcado por vergonha: a landing
afirma "Ninguém precisa saber da sua jornada", o que torna o sigilo um
requisito de entrada, não um diferencial.

Não estabelecido: faixa de idade, gênero, denominação religiosa, dispositivo
principal. Os três depoimentos no código têm nomes masculinos, mas são
placeholder inventados (ver Evidência) e **não** servem como prova de público.

## Product Purpose

Unchained Life é um programa de 90 dias para superar dependência de
pornografia, apoiado em três pilares: assistente de IA disponível 24/7,
comunidade anônima e princípios cristãos. Sucesso para o usuário é concluir
os 90 dias e reconstruir relações (família, fé) sem precisar expor sua
identidade.

Estado atual: **pré-lançamento**. A única função construída é a captura de
e-mail para lista de espera. Todo o resto é promessa de produto.

## Positioning

A combinação simultânea dos três pilares — IA 24/7 + comunidade anônima +
enquadramento cristão explícito — dentro de um percurso fechado de 90 dias.
Um concorrente secular não pode copiar o terceiro pilar; um grupo de igreja
não entrega os dois primeiros.

Isto é posicionamento, não resultado comprovado. Nenhuma afirmação de
eficácia pertence aqui até existir medição (ver Evidência).

## Operating Context

- Uso individual e sigiloso, não compartilhado. A pessoa pode estar acessando
  em momento de vulnerabilidade ou recaída.
- A descoberta hoje passa por lista de espera; não há fluxo de produto.
- Não estabelecido: canais de aquisição, se há acompanhamento humano por trás
  da IA, política de moderação da comunidade.

## Capabilities and Constraints

**Construído hoje**
- Captura de e-mail gravando na tabela `waitlist` do Supabase: `id` (uuid),
  `email` (unique), `created_at`, `source` (default `landing_page`).
- RLS ativo: policy de `INSERT` pública para o role `anon`; nenhuma policy de
  `SELECT`, então a leitura da lista exige service role.
- Interface inteira em pt-BR.

**Não construído** (tudo isso é promessa da landing, não funcionalidade)
- Assistente de IA, comunidade anônima, trilha de 90 dias, rastreamento de
  progresso, autenticação, criptografia de dados do usuário, recursos bíblicos.

**Restrições técnicas**
- Stack existente: Vite 5 + React 18 + TypeScript + Tailwind 3 +
  `@supabase/supabase-js`; ícones por `lucide-react`.
- Variáveis de ambiente obrigatórias: `VITE_SUPABASE_URL` e
  `VITE_SUPABASE_ANON_KEY`. `supabase.ts` não valida ausência — falha em
  runtime se faltarem.
- Superfície canônica decidida pelo dono (06/12/2026): o **app React/Vite**.
  A `index.html` estática atual (gradiente roxo, submit via `alert()`) está
  aposentada e deve virar apenas o shell do Vite.

**Estrutura (corrigida em 06/12/2026)**
- Código em `src/`: `src/components/` (Hero, Features, SocialProof,
  WaitlistForm, Footer), `src/lib/supabase.ts`, `src/App.tsx`,
  `src/main.tsx`, `src/index.css`.
- `index.html` é apenas o shell do Vite. A página estática paralela
  (gradiente roxo, submit via `alert()` que descartava o e-mail) foi
  removida.
- Verificado: `tsc --noEmit` e `eslint` limpos, `vite build` passa, e o
  React monta em 1440×900 e 390×844 sem erro de console.

**Fragilidade conhecida, ainda não tratada**
- `src/lib/supabase.ts` chama `createClient` direto com as variáveis de
  ambiente, sem validar. Se `VITE_SUPABASE_URL` ou
  `VITE_SUPABASE_ANON_KEY` faltarem no deploy, o módulo lança no import e
  a página inteira fica **em branco**, sem mensagem. As variáveis estão
  documentadas em `.env.example`.

## Brand Commitments

- Nome: **Unchained Life**. Tagline: "Quebre as correntes. Viva livre."
- Enquadramento cristão explícito e central, não ornamento.
- Promessas feitas ao usuário na landing, que passam a ser compromissos:
  anonimato, privacidade total, e "nunca compartilharemos seu email com
  terceiros".
- Identidade visual **própria e independente** da Obolari Academy
  (confirmado em 06/12/2026): `brand/paleta.md` descreve a marca Obolari
  (verde-limão `#CBEF4B`, fundo creme, Bricolage/Inter/JetBrains Mono) e
  **não se aplica** a este produto. `research/`, `videos/` e `materiais/`
  pertencem à operação de conteúdo da Obolari e também não são contexto deste
  app — mesmo dono, produtos separados.
- Nenhuma identidade visual própria foi definida ainda. O roxo/azul atual é
  código incumbente, não decisão de marca.

## Evidence on Hand

**Nenhuma.** Confirmado pelo dono em 06/12/2026.

Os quatro números e os três depoimentos em `SocialProof.tsx` são placeholder
inventados:
- "87% de taxa de sucesso após 90 dias" — sem estudo, piloto ou medição.
- "5.000+ vidas transformadas" — o produto não lançou; não há usuários.
- Depoimentos de "Rafael S.", "Lucas M." e "Pedro A." — pessoas fictícias.
- "24/7" e "100% anônimo" descrevem funcionalidade não construída, logo são
  promessa, não prova.

Consequências que todo trabalho futuro deve respeitar:
1. Não reapresentar esses números nem gerar substitutos plausíveis.
2. Não produzir novos depoimentos, logos de clientes, benchmarks ou contagens
   de usuários.
3. "87% de eficácia" é afirmação de resultado em saúde comportamental.
   Publicar sem base é risco legal e destrói a credibilidade junto a um
   público que já foi enganado por promessas fáceis.

**Resolvido em 06/12/2026.** `SocialProof.tsx` foi substituído por
`src/components/Transparency.tsx`, que assume o pré-lançamento como
argumento em vez de esconder: declara que não há estatística, depoimento nem
contagem de usuários, e explica o que é pedido (só o e-mail) e o que é feito
com ele. Também saíram "programa estruturado e **comprovado**"
(`Features.tsx`) e "princípios cristãos **que transformam vidas**"
(`Hero.tsx`), que eram a mesma classe de afirmação sem base.

**Único ativo real disponível:** a palavra do fundador. O componente tem um
bloco `founder` que só renderiza quando preenchido com texto autoral; está
vazio até o Maxwell escrever. Esse conteúdo não pode ser gerado.

## Product Principles

1. **Anonimato é arquitetura, não feature.** Qualquer decisão que exponha
   identidade — login social, perfil público, e-mail identificável em
   comunidade — contraria o produto.
2. **Nenhum número de resultado sem medição.** Até existir dado próprio, a
   persuasão vem do método e da transparência, não de estatística.
3. **Honestidade de pré-lançamento.** A interface descreve o que o app *será*,
   sem sugerir base de usuários ou histórico que não existe.
4. **O enquadramento cristão é central e explícito**, assumido desde o
   primeiro viewport, não suavizado.
5. **Tom sem julgamento.** O usuário chega envergonhado; a interface não
   acrescenta culpa.

## Accessibility & Inclusion

Nenhum requisito específico foi estabelecido pelo dono. Fato de produto
relevante para decisões futuras: o usuário pode acessar em estado de
vulnerabilidade emocional, o que pesa a favor de baixa carga cognitiva e
contra padrões de urgência ou pressão.

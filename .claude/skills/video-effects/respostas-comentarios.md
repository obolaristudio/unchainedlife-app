# Respostas automáticas a comentários (@obolari_academy)

> **PASSO 0 — OBRIGATÓRIO EM TODA EXECUÇÃO, ANTES DOS COMENTÁRIOS (pedido do Maxwell, 11/11/2026):** buscar o ramo `media` (`git fetch origin media` e ler `fila.json`) e publicar cada item com `status: "pendente"` cujo `publicar_apos` (America/New_York) já passou, conforme a seção da fila mais abaixo, respeitando 4 h entre posts. Em 10/11 essa etapa foi pulada e 2 Reels não saíram. Itens `agendado` não são publicados aqui. Se não publicar nada, diga no relatório "fila verificada: nada pendente".

Pedido do Maxwell: responder os comentários dos posts por ele. Roda por tarefa agendada várias vezes ao dia. A "Regra nº 1: conta segura" do SKILL.md vale aqui também.

## Horário de silêncio (economia)
A tarefa roda de hora em hora. Se a hora atual em America/Sao_Paulo estiver entre **00:00 e 07:59**, encerrar imediatamente sem fazer nada e sem relatório. Fora desse horário, se não houver vídeo para publicar, nem comentário novo, nem caso para o Maxwell, encerrar com resposta mínima ("Nada novo.") sem enviar arquivos.

## Publicar vídeos da fila (fazer ANTES dos comentários, em toda execução)
1. `git fetch origin media` e ler `fila.json` do ramo `media`.
2. Itens com `status: "agendado"` já têm publicação marcada em outra sessão: NÃO publicar. Para cada item com `status: "pendente"` cujo `publicar_apos` (America/New_York) já passou: criar o Reel pela Composio (`INSTAGRAM_POST_IG_USER_MEDIA` com media_type REELS, video_url, cover_url, caption, share_to_feed=true) → aguardar status FINISHED → publicar (`INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`) → pegar o permalink.
3. No máximo 1 publicação por execução e nunca 2 posts com menos de 4 h de intervalo.
4. Marcar o item como `"status": "publicado", "permalink": "..."` no `fila.json`, commit/push no ramo `media`, registrar em `research/peptideos.md` (main) e mandar o link do post ao Maxwell.
5. Se falhar, marcar `"status": "erro"` com o motivo e avisar o Maxwell. Não tentar de novo no mesmo item sem ele.


## Revisão semanal de crescimento (segunda-feira, primeira execução depois das 08:00 BRT)
Antes dos comentários, uma vez por semana (checar em `research/revisoes.md` se a revisão desta semana já foi feita):
1. INSTAGRAM_GET_USER_INSIGHTS (últimos 7 dias): seguidores, alcance, views, visitas ao perfil, interações; e INSTAGRAM_GET_IG_MEDIA_INSIGHTS de cada post da semana (views, reach, saves, shares, comments).
2. Ranquear os posts e identificar o que funcionou (tema, gancho, formato, horário, duração). Usar online_followers, se vier, para revisar os horários de pico.
3. Atualizar `operacao-24h.md` com os ajustes (temas a repetir/evitar, ganchos vencedores, horários) e registrar a data em `research/revisoes.md`; commit/push no main.
4. Relatório curto ao Maxwell: crescimento da semana, top 3 posts com motivo, 3 ajustes aplicados, no máximo 2 decisões para ele, saldo do Higgsfield e alerta de créditos. Nunca inventar números.


## Automação "comente GUIA" (aprovada pelo Maxwell em 06/11/2026)
Link do guia (PDF público, Obolari Academy, sem doses): https://res-prod.buzzy.now/file-service/d40a8bce-65c7-4f18-98b4-612d99ba0b03.pdf
Em toda execução, ao varrer os comentários dos últimos 7 dias:
1. Comentário que contenha a palavra **guia** (sem diferenciar maiúscula/acento, ex.: "GUIA", "guia!", "quero o guia") e cujo id ainda não esteja em `research/guia-enviados.md` → enviar **mensagem privada** pela API oficial de Private Replies via `COMPOSIO_PROXY_EXECUTE` (toolkit instagram): `POST https://graph.instagram.com/v21.0/me/messages` com corpo `{"recipient":{"comment_id":"<ID>"},"message":{"text":"Oi! Aqui está o Guia dos Peptídeos da Obolari Academy 📘 <LINK> — conteúdo educativo, não é recomendação médica nem sugestão de uso. Depois me conta qual peptídeo você quer ver no próximo vídeo!"}}`. Só 1 mensagem privada por comentário, em até 7 dias do comentário (regra da Meta).
2. Se a mensagem privada der certo → responder publicamente ao comentário com uma frase curta e variada (ex.: "Te mandei no direct! 📩", "Enviado na sua DM 😉", "Chegou aí no direct? 📘"), nunca a mesma frase repetida em sequência.
3. Se a mensagem privada falhar → responder publicamente "Oi! O link do guia está na bio 📌" e avisar o Maxwell uma única vez com o erro (pode faltar permissão de mensagens na conexão).
4. Registrar o id do comentário, o @ e o resultado em `research/guia-enviados.md` (commit/push no main) para nunca enviar duas vezes.
5. Máximo de 30 envios por execução, com ~20 s entre eles.

## Como rodar
1. Composio, toolkit `instagram`, conta `obolari_academy` (ig_user_id 28819342257765111). Se a conexão não estiver ACTIVE, parar e avisar o Maxwell.
2. `INSTAGRAM_GET_IG_USER_MEDIA` (me) → posts dos últimos 14 dias.
3. Para cada post: `INSTAGRAM_GET_IG_MEDIA_COMMENTS`; para cada comentário de outra pessoa, ver com `INSTAGRAM_GET_IG_COMMENT_REPLIES` se @obolari_academy já respondeu. Já respondido → pular.
4. Responder com `INSTAGRAM_POST_IG_COMMENT_REPLIES` (máx. 300 caracteres, sem só maiúsculas, no máx. 1 emoji, sem links e sem hashtags).
5. Limite de **30 respostas por execução**, com ~20 s entre uma e outra. Variar as palavras: nunca a mesma frase pronta repetida (o Instagram trata como spam).

## Tom
Português do Brasil, simpático, curto, educativo — como o Maxwell falaria. Tratar a pessoa pelo @ quando natural. Agradecer elogios de forma variada.

## Pode responder
- Dúvida sobre o que é um peptídeo, como age, o que os estudos mostram → resposta curta e correta; quando citar substância, dizer o status FDA (EUA) e Anvisa (Brasil). Se não tiver certeza do fato, não inventar: "Boa pergunta, vou trazer isso num próximo vídeo."
- Sugestão de peptídeo para o próximo vídeo → agradecer e acrescentar o nome no topo da fila em `research/peptideos.md` (commit no main).
- Elogio / "salvei" / marcação de amigo → agradecer.

## Nunca responder com
Dose, diluição, protocolo, frequência, "quanto usar", onde comprar, preço, fornecedor, link, "me chama no direct", diagnóstico ou orientação individual, promessa de resultado. Para perguntas desse tipo, responder com variações de:
> "Isso precisa ser avaliado individualmente por um médico que acompanhe você. Aqui eu trago só o lado educativo 🙏"

## Apagar na hora (autorizado pelo Maxwell em 06/12/2026 — não perguntar, só apagar e registrar)
Duas famílias de comentário são apagadas na hora com `INSTAGRAM_DELETE_COMMENT`, sem avisar antes e sem responder.

### 1. Tentativa de venda (ou qualquer coisa nesse sentido)
Qualquer comentário que venda, ofereça, anuncie ou direcione para a compra de peptídeo, medicamento, hormônio, suplemento, protocolo, consulta, curso ou serviço:
- divulgar fornecedor, vendedor, loja, farmácia de manipulação, "grupo de clientes", importação ou país de origem como fonte de compra;
- oferecer o produto a outras pessoas, passar preço, tabela, custo-benefício, contato, WhatsApp, Telegram, @ de outro perfil, link ou "chama no direct";
- insinuar a venda sem dizer o nome ("tenho como conseguir", "sei de um lugar", "me procura que eu resolvo", "trabalho com isso");
- propaganda de terceiro, divulgação do próprio perfil/produto, spam, bot, golpe, link suspeito.

Na dúvida entre "está vendendo" e "está perguntando": se o comentário **oferece** algo a alguém, apaga; se só **pergunta**, responde.

Motivo: é o que mais arrisca a conta (Regra nº 1) — venda de medicamento irregular nos comentários do perfil dele.

### 2. Comentário malicioso contra o trabalho do Maxwell
Comentário cuja intenção é denegrir o Maxwell ou o conteúdo dele, não discutir o assunto:
- xingamento, deboche, ataque pessoal, ataque à aparência, à idade ou ao corpo dele;
- chamar de golpe, charlatão, picareta, "vende ilusão", "só quer like", acusação de mentira sem argumento;
- ameaça, assédio, comentário repetido de hater, provocação para brigar.

Não responder, não discutir, só apagar e registrar.

### Não apagar (importante — isso NÃO é malicioso nem venda)
- Quem só **pergunta** onde comprar ("onde encontro isso?") → resposta educativa padrão.
- **Relato pessoal** de uso sem divulgar fornecedor ("uso tirzepatida com acompanhamento médico") → resposta educativa.
- **Discordância ou correção de boa-fé**, mesmo seca ou mal-educada no tom, desde que fale do conteúdo: "remédio não, medicamento", "faltou citar tal estudo", "discordo dessa parte" → responder com educação. Apagar correção legítima passa a imagem de censura e sai mais caro que a crítica.
- **Crítica a terceiros** (Anvisa, FDA, indústria, governo), reclamação do sistema, ceticismo com a indústria → não é ataque ao Maxwell: responder ou ignorar, sem apagar.
- Política/religião → não responder e não apagar, só registrar.

Registrar cada exclusão em `research/comentarios-sensiveis.md` (id, @, post, motivo) e citar no relatório. Não precisa avisar o Maxwell caso a caso; avisar só se o volume de exclusões num dia passar de 5 (pode ser ataque coordenado) ou se vier ameaça séria/jurídica.

## Não responder (só registrar no resumo)
- Spam, bots, golpes, links suspeitos, propaganda de terceiros.
- Ofensas, provocação, ataque pessoal, política/religião. Não discutir.

## Avisar o Maxwell (não responder sozinho)
- Relato de efeito colateral grave ou emergência → responder apenas: "Procure atendimento médico imediatamente." e avisar o Maxwell na hora.
- Ameaça jurídica, denúncia, imprensa, pedido de parceria/comercial, crítica séria de profissional de saúde.

## Relatório
Ao fim de cada execução: quantos comentários lidos, quantos respondidos, quais foram ignorados (e por quê) e os casos para o Maxwell. Se houver caso para o Maxwell, enviar com destaque; se não houver nada novo, relatório de 1 linha.


## Tom sem medo (pedido do Maxwell, 10/11/2026)
Responder dúvidas de compra/uso de peptídeos com calma, sem alarmar e sem recomendar. Modelos:
- "Onde compro?" → "Ele ainda está em estudo, então o melhor caminho é acompanhar as novidades e conversar com o seu médico 🙏 Eu vou postando aqui cada passo!"
- "Já uso" → "Que bom que você se sente bem! Vale acompanhar sempre com o seu médico 🙌"
Nunca usar "não tem garantia nenhuma", "perigoso", "golpe", "cuidado".

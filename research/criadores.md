# Criadores de referência (peptídeos)

A rotina valida cada @ com `gpt_social.analyze_creator`; se não existir ou não falar de peptídeos, remove da lista.
Prioridade: internacionais com base em evidência. Brasileiros: só termômetro do que está em alta.

## Internacionais (prioridade, validar)
- peterattiamd
- biolayne
- strongerbyscience
- nutritionmadesimple

## Brasil (termômetro)
- drthiagobechara

## Excluídos (conteúdo de dose/anabolizantes — não usar nem como referência)
- sgt.lacerda_nutricao

## Verificações da rotina de 11/12/2026
- `peterattiamd` — OK (20 posts analisados). Melhor viral de peptídeo da biblioteca: BPC-157.
- `biolayne` — OK (20 posts). Viral recente de GLP-1 (03/12).
- `drthiagobechara` — OK (15 posts). Termômetro BR; posta peptídeo quase todo dia.
- `strongerbyscience` — só publica carrossel; 0 vídeos indexados. Não serve para pesquisa de Reels.
- `nutritionmadesimple` — **falhou**: "não é conta Business/Creator pública no Instagram". Não dá para analisar pelo gpt.social; remover ou substituir.

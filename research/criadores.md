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

## Atualização 04/12/2026 (rotina da madrugada)
- Instagram: jayfeldmanwellness, drwilliamseeds e bengreenfieldlife falharam no gpt_social ("not a public Business or Creator account"); peterattiamd e hubermanlab sem peptídeos nos últimos 30 dias.
- Fonte que funcionou: busca no YouTube (yt-dlp, filtro "este mês") + gpt_social.analyze_post para transcrição. YouTube bloqueia download de legendas ("Sign in to confirm") em parte dos vídeos.
- Bons achados (evidência): YouTube NutritionMadeSimple (Gil Carvalho), DrBradStanfield, DrAlexTatem (atenção: vende programa de peptídeos), TheInfographicsShow.

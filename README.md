# Arte dos posts da Kenaro (@kenaro.br)

Só sites e sistemas. Sem chaves aqui: DRAFT_KEY e CRON_SECRET ficam na Vercel (projeto kenaro-instagram).

Gerar artes (feed 1080x1350 + story 1080x1920):

    python3 -I scripts/gerar_arte.py <posts.json> <pasta_saida> fontes fundos

O logo do topo vem de logo/logo-branco-transparente.png (o script acha sozinho).

- fundos/indice.md: qual fundo combina com cada tema (sistemas/ prontos; sites/, datas/ e carrossel/ ainda faltam; prompts em fundos/prompts.md)
- exemplo/posts.json: modelo do post das 9h; exemplo/carrossel.json: modelo do carrossel das 18h (ter e qui)
- semana-21-12/: 4 posts aprovados de 21 a 24/12
- teste-20-12/: post de teste e passos para publicar
- rotina/prompt-rotina.md: regras da rotina diária (rotina/prompt-rotina-novo.md: versão com carrossel e datas, 21/12); rotina/historico.md: o que já foi postado

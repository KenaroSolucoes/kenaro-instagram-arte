# Post de teste 20/12 (só depois do sim do Marcos)

Deploy com a liberação de teste: dpl_EqPnKG5o4LRa9Vf3GsyJ7Zd59NfD (READY, produção).
Base: https://kenaro-instagram.vercel.app

1. POST /api/draft
   Header: Authorization: Bearer <DRAFT_KEY da Vercel>, Content-Type: application/json
   Corpo: date "2026-12-20", pilar, title e caption de posts.json (nesta pasta),
   image_base64 = base64 de 2026-12-20.jpg, story_base64 = base64 de 2026-12-20-story.jpg,
   teste: true   (sem isso o servidor recusa domingo)
   Esperado: {"ok":true,"id":...}

2. GET /api/cron
   Header: Authorization: Bearer <CRON_SECRET da Vercel>
   Esperado: {"acao":"publicado","media_id":...,"story":"publicado"}
   Publica feed e story do @kenaro.br na hora (PUBLICAR=sim, depois das 9h).

3. Conferir: GET /api/conta (media_count 1) e GET /api/agenda (20/12 publicado).

Não mexe nos posts de 21 a 24/12.

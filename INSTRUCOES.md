# Rotina diária de posts – GW Fotovoltaica (Green World Energia Solar)

Este repositório é a base da rotina automática de posts do Instagram @gwfotovoltaica e da página do Facebook
"GW Fotovoltaica - Energia Solar Rio Preto". Dono: Maicon Silva. Ele só aprova as artes; o Claude monta e publica.

## Visão geral do dia
1. **Manhã (tarefa agendada):** escolher o tema do dia → escolher a foto → gerar arte (feed + stories) → escrever legenda → subir para `posts/AAAA-MM-DD/` → mandar para o Maicon aprovar.
2. **Aprovação:** o Maicon responde na mesma conversa ("ok", ou pede ajustes). Sem "ok" explícito, NADA é publicado.
3. **Publicação:** depois do "ok", agendar com `send_later` uma mensagem para esta mesma conversa no horário do dia (ver tabela). Quando ela chegar, publicar via Windsor.ai e registrar.

## Passo 0 – checar se o dia já está coberto
Ler `posts.json`. Se já existe entrada com a data de hoje (qualquer status diferente de `rejeitado`), não fazer nada e encerrar avisando em uma linha.

## Passo 1 – tema do dia (calendário)
| Dia | Modelo (selo) | Pilar | Público | Horário |
|---|---|---|---|---|
| Seg | OBRA REAL | Obras/cases | Não tem solar | 20:00 |
| Ter | MITO OU VERDADE? | Quebra de objeção | Não tem solar | 20:00 |
| Qua | JÁ TEM SOLAR? | Manutenção | Já tem solar | 20:00 |
| Qui | OBRA REAL | Obras/cases | Não tem solar | 20:00 |
| Sex | PARCELA × CONTA | Oferta/financiamento | Não tem solar | 12:00 |
| Sáb | JÁ TEM SOLAR? | Ampliação/bateria/monitoramento | Já tem solar | 20:00 |
| Dom | BASTIDORES | Confiança | Os dois | 20:00 |

Horários vêm dos "Horários ativos" do Meta Business Suite (IG ativo 19h–20h, FB 21h–22h). Fuso: America/Sao_Paulo.
Escolher a pauta em `pautas.md` que ainda não foi usada (ver `posts.json`). Pode criar pautas novas no mesmo espírito.

## Pesquisa de concorrentes (pedido do Maicon em 12/10: "sempre me traga coisas novas")
Toda semana (tarefa de domingo) pesquisar o que os concorrentes que mais performam estão fazendo (Biblioteca de Anúncios da Meta para Rio Preto e Brasil, perfis de energia solar com mais engajamento), registrar ganchos/formatos novos em `pautas.md` (seção NOVAS) e dar prioridade a essas pautas nos posts da semana. Nunca copiar arte nem citar concorrente pelo nome; adaptar às regras da GW.

## Passo 2 – foto
`fotos.json` lista as fotos de `fotos/`. Usar só `status: disponivel` e `tipo: instalacao` (as `antes_sem_placas` servem só para posts de "antes e depois" ou bastidores).
- OBRA REAL: preferir foto com `placas` preenchido (os números aparecem na arte). Se não houver, usar foto de drone bonita e trocar os números por um texto (`sub`), sem inventar quantidade de placas.
- Não repetir a mesma `obra` dois dias seguidos. Olhar a foto antes de usar (abrir a imagem) e conferir: placas visíveis, sem pessoas identificáveis, sem placa de carro legível, sem marca de equipamento.
- Depois de publicar, marcar `status: usada` e `uso: AAAA-MM-DD`.

## Passo 3 – arte
`python3 arte.py spec.json posts/AAAA-MM-DD/arte` gera `arte_feed.jpg` (1080x1350) e `arte_story.jpg` (1080x1920).
Visual = estilo "título grande" aprovado pelo Maicon em 13/10 (inspirado no visual de @solarpower_br, mas com logo, cores e fotos reais da GW; nunca copiar texto nem arte deles): foto real em tela cheia, véu verde-escuro, título enorme em Bebas Neue com linhas brancas + linhas de destaque (amarelo ou verde), texto de apoio, números opcionais, rodapé "Economia média de 80% · Rio Preto e região" + pílula verde com o WhatsApp.
Campos do spec (detalhes no topo do arte.py): `foto`, `titulo` (linhas com `\n`; linha entre `*asteriscos*` sai na cor de destaque; títulos curtos e fortes, 2–4 linhas), `sub`, `placas` (gera as caixas de números) ou `stats`, `selo` (etiqueta pequena acima do título, ex. "OBRA REAL", "MITO OU VERDADE?"), `layout` ("topo" ou "esquerda"), `acento` ("amarelo" ou "verde"), `fy`, `tsize`.
Temas de calendário que funcionam nesse estilo: datas comemorativas, estações (verão = mais geração), fim de ano/planejamento, empresas.
Abrir as duas imagens geradas e conferir: texto legível, nada cortado, logo visível. Ajustar `fy`/`tsize`/`layout` se precisar.
Ferramenta de criação: Claude Design (o Maicon não usa mais Canva); Reels são editados pelo Claude a partir dos vídeos que ele mandar.

## Regras fixas (do Maicon)
- SEM ENTRADA + CARÊNCIA na 1ª parcela: confirmado pelo Maicon em 20/10. Pode usar nos posts de oferta, sempre com "mediante simulação e aprovação de crédito"; não citar quantos meses de carência (não informado).
- Escrever "simulação gratuita" (nunca "simulação grátis"/"simule grátis") — pedido do Maicon em 15/10.
- PÚBLICO-ALVO (decisão do Maicon em 13/10): quem paga ACIMA DE R$ 400 de conta de luz, em Rio Preto e região. Ganchos e números devem falar com esse público ("Sua conta passa de R$ 400?", kits de 8 placas para cima). Evitar conteúdo que atraia conta baixa.
- Economia prometida: "média de 80%" na conta (nunca "até 95%").
- Geração: SEMPRE 75 kWh/mês por placa. Tarifa CPFL: R$ 0,89/kWh. Economia = placas × 75 × 0,89 (o arte.py já faz).
- WhatsApp: (17) 99671-7575 (nunca o antigo 3363-5028). Rio Preto e região. 7 anos de mercado.
- NUNCA citar marca de equipamento (painel, inversor, microinversor, bateria).
- NUNCA citar nome de cliente nem endereço.
- Não inventar números (percentuais de perda, preços, prazos de payback) sem fonte; preferir afirmações gerais e verdadeiras.
- Preços e parcelas: usar SOMENTE `financiamento.json` (tabela da Sol + simulação de 09/10). Nos posts, mostrar a menor parcela (96x) ou 84x, sempre com "a partir de" e "taxa de 1,95% a.m. mediante simulação e aprovação de crédito" (na arte, um asterisco; na legenda, a frase completa). Kits da campanha (8, 12 e 16 placas, com microinversor) têm prioridade nos posts de oferta. Comparar a parcela com o valor da energia gerada (`energia_gerada_vale_R$_mes`), sem prometer conta zerada (sempre sobra a taxa mínima da CPFL).

## Passo 4 – legenda
Tom próximo, regional, direto. Estrutura: gancho na 1ª linha (com 1 emoji) → 2–3 frases de valor → CTA com WhatsApp (17) 99671-7575 → 4–6 hashtags (#energiasolar #riopreto #sjriopreto + específicas + #gwfotovoltaica). Máx. ~600 caracteres. Salvar em `posts/AAAA-MM-DD/legenda.txt`.

## Passo 5 – subir e pedir aprovação
`git add`, commit e push. Os arquivos ficam públicos em
`https://raw.githubusercontent.com/fcngbzgrbk-arch/gw-posts/main/posts/AAAA-MM-DD/arte_feed.jpg` (idem `arte_story.jpg`).
Registrar em `posts.json` com status `aguardando_aprovacao`.
Mandar ao Maicon (SendUserFile com as 2 imagens + SendUserMessage com a legenda) e perguntar: "Aprova para hoje às HH:MM? Responda ok ou diga o que mudar."

## Passo 6 – após o "ok"
ANTES de agendar: reler `posts.json` (git pull). Se o dia já estiver `aprovado` com `agendamento`, NÃO agendar de novo (evita post duplicado). Antes de publicar (passo 7), conferir que o status ainda não é `publicado`.

Agendar `send_later` (initiation `human_request`) para o horário do dia com a mensagem
"PUBLICAR post AAAA-MM-DD agora (aprovado pelo Maicon)". Atualizar `posts.json` → `aprovado`. Push.
Se o "ok" chegar depois do horário, publicar na hora.

## Passo 7 – publicar (quando a mensagem agendada chegar)
Windsor.ai `execute_action`:
1. connector `instagram`, account `17841428432441084`, action `create_image_post`, params `{image_url: <arte_feed raw URL>, caption: <legenda>}`
2. connector `instagram`, mesma conta, action `create_story`, params `{image_url: <arte_story raw URL>}`
3. connector `facebook_organic`, action `create_photo_post`, params `{image_url: <arte_feed raw URL>, caption: <legenda>}` — publicar nas DUAS páginas (decisão do Maicon em 09/10, até ele escolher a oficial):
   - account `110901733778456` ("GW Fotovoltáica", facebook.com/gwfotovoltaica, página antiga com o público)
   - account `430641700123072` ("GW Fotovoltaica - Energia Solar Rio Preto", ligada ao Instagram)
Registrar os IDs retornados em `posts.json` (status `publicado`), marcar a foto como usada em `fotos.json`, push, e avisar o Maicon em uma linha. Se alguma ação falhar, avisar qual e por quê; não repetir uma ação que já deu certo.

## Skills de marketing (instaladas em 11/11/2026)
A pasta `marketing-skills/` tem métodos prontos (licença MIT, origem: github.com/coreyhaines31/marketingskills, versão em VERSAO.txt). Antes de criar legenda, anúncio, roteiro de Reels, oferta ou página, leia o SKILL.md da skill certa:
- Posts/legendas/calendário: `social/` · Roteiro de Reels: `video/` · Anúncio Meta: `ad-creative/` e `ads/`
- Texto de venda: `copywriting/` e `copy-editing/` · Oferta/Black Friday: `offers/` · Gatilhos: `marketing-psychology/`
- Página de captação/landing: `cro/` e `lead-magnets/` · Indicação de clientes: `referrals/` · Concorrentes: `competitor-profiling/` · Plano de conteúdo: `content-strategy/`
O contexto da GW que elas pedem está em `.agents/product-marketing.md`. As regras desta INSTRUCOES.md sempre prevalecem sobre as skills.

Atualizado em 25/11/2026: pacote completo (53 skills). Além das já citadas, úteis para a GW: `marketing-plan`, `marketing-ideas`, `ab-testing`, `customer-research`, `sales-enablement` (material de venda), `emails`, `sms`, `analytics`, `conversion-tracking`, `seo-audit` e `ai-seo` (site), `public-relations`, `community-marketing`, `events`, `free-tools` (ex.: calculadora de economia), `pricing`, `competitors`.

## Reels com Remotion (instalado em 11/11/2026)
Para Reels de obra/foto, use o modelo em `remotion/` (ver remotion/LEIA.md) no lugar do HTML+Playwright antigo. Entregue SEM música (o Maicon escolhe o áudio em alta no app).

## Reels "texto rápido" (11/11/2026)
Modelo preferido para Reels: `KineticReel` em remotion/src/KineticReel.tsx (2 a 4 palavras por tela, ~1,5 s cada, uma palavra destacada em amarelo, foto de obra escurecida ao fundo, barra de progresso e fechamento "Comenta CONTA"). Exemplos de roteiro em remotion/reels-semana/k*.json. Render: `npx remotion render src/index.ts KineticReel out/x.mp4 --props=arquivo.json`.
Todo Reels termina com "Comenta CONTA" → o Maicon (ou a Sol) responde no direct com a simulação gratuita.

## /corte (tirar pausas de vídeo falado)
`python3 tools/corte.py entrada.mp4 saida.mp4 [--ruido -32] [--pausa 0.45]` — corta silêncios, mantém um respiro nas bordas. Legenda automática da fala ainda NÃO está disponível na nuvem (download do modelo de transcrição bloqueado); fazer no computador do Maicon quando estiver conectado.

## Claude Ads (instalado em 25/11/2026)
Pasta `claude-ads/` (licença MIT, github.com/AgriciDaniel/claude-ads, versão em VERSAO.txt): skill de tráfego pago. Para auditar, planejar, otimizar ou criar anúncios Meta da GW, leia primeiro `claude-ads/ads/SKILL.md` e depois a skill do assunto em `claude-ads/skills/` (ads-meta, ads-audit, ads-optimize, ads-budget, ads-creative, ads-test, ads-math, ads-competitor, ads-report, ads-landing, ads-plan).
Dados da conta: Meta Ads 28918265461145078, campanha 120250148228720336, conjunto 120250159622700336; anúncios I1–I4. Regra do Maicon: NÃO criar, ativar, pausar ou mudar verba sem o "ok" dele (a skill também só faz rascunho sem aprovação). Métrica principal: custo por conversa no WhatsApp e quantas viram visita técnica.

## Social Media Skills (instalado em 25/11/2026)
Pasta `social-media-skills/` (MIT, github.com/charlie947/social-media-skills, versão em VERSAO.txt): 17 skills de conteúdo. Úteis para a GW: `hook-generator` (ganchos), `reels-scripting` (roteiro de Reels), `content-matrix` (pautas), `niche-research`, `post-scorer` (nota do post antes de publicar), `profile-optimizer` (bio do Instagram), `pinned-comment`, `analytics-dashboard`. Várias foram pensadas para LinkedIn: adaptar para Instagram/Facebook. Elas leem `about-me.md` e `voice.md` (na raiz do repositório, montados com as regras da GW). As regras desta INSTRUCOES.md prevalecem.

## Frontend Design (25/11/2026)
Skill oficial da Anthropic, já disponível nas sessões do Claude e copiada em `frontend-design/` para referência. Usar ao criar página de captação/landing page, site da GW ou artes em HTML: direção visual intencional, tipografia e layout sem cara de modelo pronto. Manter a identidade da GW (verde-escuro, verde-limão/verde #22C55E, amarelo #FACC15, Bebas Neue + Poppins).

## Carrossel (25/11/2026)
Posts com `"formato": "carrossel"` em posts.json: gerar com `python3 carrossel.py posts/DATA/carrossel.json posts/DATA` (capa no estilo arte.py + slides no mesmo molde + slide final com WhatsApp). Publicar no Instagram com `create_carousel_post` (image_urls = slides em ordem, raw.githubusercontent), story com arte_story.jpg (capa) e no Facebook só a capa (arte_feed.jpg) com a mesma legenda. Legendas sem "emoji como marcador" e sem travessão longo (regras anti-IA da skill social).

## Modelo "foto em destaque" (pedido do Maicon em 04/12)
Para fotos de obra que ele manda: `python3 tools/foto_destaque.py spec.json pasta` (foto clara em tela cheia, sem véu escuro, texto só numa faixa embaixo). `"modo":"mosaico"` com 3 fotos = 1 grande + 2 menores (a opção que ele escolheu na ampliação de 04/12). `"modo":"mosaico_h"` = foto deitada grande em cima + 2 menores embaixo (bom quando a melhor foto é horizontal). Ele mandou fotos com "montar imagem e destacar instalação" = usar este modelo e publicar no FB + IG após o ok. Spec: `fotos`, `modo`, `fy`, `selo`, `titulo` (linha com *...* em amarelo), `sub`. Ele NÃO gostou do véu escuro do arte.py em foto de obra: "quero a foto em evidência".

## Arte neon "projeto personalizado" (aprovada pelo Maicon em 30/12: "gostei, poderia ser um pouquinho melhor")
`python3 tools/neon_projeto.py pasta` — fundo verde-escuro com grade, molduras neon verdes, título com destaque amarelo brilhando, 3 painéis numerados (01 telhado/drone, 02 projeto das placas, 03 estudo de sol e sombra + legenda), botão verde com WhatsApp. Usar quando ele mandar drone + layout + mapa de sombra de um cliente. Próxima versão: caprichar mais (ele achou que dá para melhorar).

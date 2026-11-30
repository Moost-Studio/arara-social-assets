# Semana 30/11 a 06/12/2026, v2 (PROPOSTA, aguardando aprovação do Rodrigo)

Revisado na quinta 26/11 pelo arara-plano-semanal. A v1 (19/11) não recebeu OK e foi escrita antes das regras de 23/11 (voz e coesão, sistema de layout, Quiz da Rara, Raro caipira). Esta v2 reescreve todos os textos com essas regras. A v1 está em `_historico/planos/semana_30_06_plano_v1_20261119.md`.
Nada gerado e nada agendado. A produção é amanhã, sexta 27/11 às 9h, e só roda com o seu OK.

## Regras aplicadas
- Sistema de layout de 23/11 (`semana_23_29_feed/html/ds.py`): leitura E→D e cima→baixo, Nunito com hierarquia fixa, Mochiy só no "Bora de novo?", seta única redonda, badge de idioma padrão, balão só em conversa, CTA final fora do balão.
- Voz e coesão de 23/11: frases completas com conectivos, contexto antes da piada, ironia sinalizada, assunto do dia nomeado. Jargão íntimo só no modo carente. Bom dia sem jargão. Raro caipira ("Ooooopaaa, bão?", "uai", "sô"), sempre "história".
- Post às 12h (America/Sao_Paulo), domingo sem post. Stories no máximo 3 por dia, sem enquete, sem sticker de quiz, sem caixinha, sem reels.
- Sem travessão e sem dois-pontos nas artes e legendas. Tutora feminina. Bordão "Bora de novo?".
- Rara: rosto livre de balão, pés no chão com sombra, rabo nunca reto, gerada dentro da cena, escala real (objetos grandes com 3x a altura dela), asa sem dedos.
- Fecho de pré-lançamento em todas as legendas, sem preço. Lançamento 20/01/2027.

## O que mudou em relação à v1
1. **Teto de 3 stories respeitado.** Na v1, os dias de Diário somavam 5 telas (8h, 13h e 3 telas às 19h). Agora, nos dias de Diário ou História do Raro, o episódio tem 2 telas às 19h, mais o Bom dia das 8h, e o próprio episódio retoma o post do dia. Nos outros dias fica 8h Bom dia, 13h Rara reage e 19h modo carente.
2. **"Traduz aí, presidente" virou Quiz da Rara**, e "presidente" saiu de todos os textos.
3. **Raro caipira.** Saíram "tchê" e "mora na Serra". Agora ele vem do interior.
4. **Mico T3 precisa de 4 quadros novos.** Revi os quadros prontos e o rabo da Rara cai reto da cadeira nos 4 (fere a regra de 17/11). Em cena com cadeira o script de curvar rasga a imagem, por isso o guia manda gerar de novo. Os balões também são do estilo quadrado antigo e o layout volta para o do Mico (texto branco sobre degradê).
5. **Todos os textos reescritos** em frases completas e conectadas.

## Base do plano
- **Desempenho (insights.py 14, hoje 26/11).** 5 seguidores (eram 4), alcance de 7 contas em 14 dias, 5 visitas ao perfil, 0 cliques no site. Os 9 posts recentes tiveram alcance de 3 ou 4 cada, 1 ou 2 curtidas e nenhum comentário. Melhor em visualizações foi o Mico do microfone mudo (25/11, 17 views), seguido do carrossel do restaurante (17/11, 13) e do Como funciona 1 (24/11, 13). Os carrosséis rendem mais views que imagem única. Stories seguem sem métrica (a API só mostra insights com mais espectadores). Leitura: o formato importa pouco nessa escala, porque quase ninguém de fora vê. O único formato que já trouxe comentário foi pergunta e resposta (banheiro, 10/11), por isso a semana tem duas peças de participação (Quiz na quinta, Teste no sábado) e um Mico na quarta.
- **Tendências (trends_scan.py, hoje).** Nada em alta no Brasil que combine com a Arara. Lá fora, Black Friday e Thanksgiving, já cobertos. Notícias com potencial para a semana 07 a 13/12 (a conferir antes de usar): curso gratuito de coreano anunciado pelo MEC e série coreana da Netflix em 11/12.
- **Datas dos próximos 14 dias (26/11 a 10/12).**
  - 30/11 Cyber Monday. Status S no calendário, fica fora por causa do teto de 3 stories.
  - 01/12 começam os pedidos do Visto de Férias-Trabalho Japão e Brasil. **Conferido hoje no site oficial da Embaixada do Japão** (br.emb-japan.go.jp/itpr_pt/11_000001_01249.html), que confirma a data de 1º/12/2026, o visto gratuito, a faixa de 18 a 30 anos, a permanência de até 1 ano e as férias como objetivo principal, com trabalho só para complementar os custos. Ganha post específico.
  - 01/12 Dia Mundial de Luta contra a Aids, 03/12 Dia Internacional das Pessoas com Deficiência e 10/12 Dia dos Direitos Humanos são datas sensíveis, sem conteúdo temático.
  - Hanucá, Sinterklaas (05/12) e Nikolaustag (06/12) são datas religiosas, fora pela regra do app.
  - Nenhuma data das línguas do app até 10/12. A próxima é 18/12, Dia da Língua Árabe (ONU).
- **Produto conferido no app** (`devfluent-app`, git pull hoje, HEAD b77cda2). Em `packages/shared/src/features.ts`, `personal-track`, `placement`, `career-plan`, `mission` e `multi-language` seguem `live`. Os textos de seg e sáb usam só o que está no `detail` desses itens e os objetivos de `datas_comemorativas.md` (entrevista, trabalho, trabalhar fora, viajar, amigos, morar fora, cultura).

## Idiomas da semana
Feed: português com telas do app (seg), japonês (ter), multi (qua, mico em inglês), inglês com espanhol, francês, italiano e alemão (qui), espanhol (sex), multi (sáb).
Bom dia 8h: hebraico, hindi, árabe, inglês, espanhol, francês, alemão. Tcheco aparece na História do Raro de quinta.
Ficam para 07 a 13/12: coreano, mandarim, russo, turco, holandês, sueco, polonês e italiano.

## Grade
| Dia | Série | Peça | Cor | Arte |
| --- | --- | --- | --- | --- |
| Seg 30 | Como funciona 2 | Uma trilha feita pro seu objetivo, 6 slides | azul padrão | poses do acervo + telas reais do app |
| Ter 01 | Rara pelo mundo | Japão abre o visto de férias-trabalho, 6 slides | rosa-claro e carmim | nova (estação de trem) |
| Qua 02 | Mico da Rara | T3 "Calma na entrevista", capa + 4 quadros | coral | 4 quadros regerados (rabo) |
| Qui 03 | Quiz da Rara | "Trabalho com vendas" em inglês, 6 slides | amarelo | capa + 2 poses |
| Sex 04 | Falso amigo | Espanhol do trabalho, 6 slides | roxo | 5 cenas novas (escritório) |
| Sáb 05 | Teste da Rara | Qual é a sua trilha?, 7 slides | azul-noite | 5 cenas novas |
| Dom 06 | sem post | | | |

Stories por dia
| Dia | 8h | 13h | 19h |
| --- | --- | --- | --- |
| Seg 30 | Bom dia hebraico | | Diário (2 telas) |
| Ter 01 | Bom dia hindi | Rara reage | Modo carente |
| Qua 02 | Bom dia árabe | | Diário (2 telas) |
| Qui 03 | Bom dia inglês | | História do Raro (2 telas) |
| Sex 04 | Bom dia espanhol | Rara reage | Modo carente |
| Sáb 05 | Bom dia francês | | Diário (2 telas) |
| Dom 06 | Bom dia alemão (11h) | | História do Raro (2 telas) |
O "Rara reage" das 13h só sai depois do post confirmado no ar.

---

## SEG 30/11. Como funciona 2, uma trilha feita pro seu objetivo
Carrossel de 6 slides, voz institucional ("a gente", "a Arara"), telas reais do app em moldura de celular, Rara de apoio no canto, de pé, com sombra.
- Slide 1 (capa). Série "COMO FUNCIONA". Título "Uma trilha feita pro *seu objetivo*". Subtítulo "Cada pessoa aprende um idioma por um motivo, por isso cada trilha começa de um jeito."
- Slide 2. Título "Primeiro, você conta por que quer aprender". Subtítulo "Pode ser uma entrevista, o dia a dia no trabalho, uma viagem, morar fora, fazer amigos ou conhecer outra cultura." Tela da escolha de objetivo.
- Slide 3. Título "Depois, você faz um teste curto de nível". Subtítulo "Assim as conversas começam no ponto certo, sem ficar fáceis nem difíceis demais." Tela do teste.
- Slide 4. Título "Aí a Arara monta a sua trilha". Subtítulo "Ela parte do seu cargo ou objetivo e vai do básico ao avançado, com revisões no caminho." Tela da trilha.
- Slide 5. Título "Quer ir além? Envie o seu currículo". Subtítulo "Com ele ou com o seu perfil profissional, a Arara sugere conversas pro dia a dia do seu trabalho." Tela do plano de carreira.
- Slide 6 (final). Título "E cada idioma tem a sua própria trilha". Subtítulo "Você troca de idioma quando quiser, sem perder o progresso." CTA "*Salva* pra lembrar como funciona quando o app chegar".

Legenda
cada pessoa aprende idioma por um motivo diferente, e é por isso que a trilha da Arara começa pelo seu 🎯

primeiro você conta o seu objetivo, depois faz um teste curto de nível, e aí a trilha se ajusta ao seu cargo ou à sua meta

salva pra lembrar como funciona quando o app chegar

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #ingles #idiomas #inglesparatrabalho #falearara

Stories
- 8h Bom dia, hebraico. Título "Bom dia!". Balão "בהצלחה". Pronúncia "behatzlachá". Tradução "boa sorte, que dê tudo certo". Apoio "É o que se deseja pra quem começa algo novo, como a sua semana."
- 19h Diário da Rara (2 telas).
  - Tela 1. "Hoje a gente mostrou no feed como a trilha da Arara é montada, e no meio disso chegou uma mensagem do meu primo Raro."
  - Tela 2. "Ele vem do interior passar uns dias aqui na cidade e chega na quinta. Por isso eu já comecei a arrumar o poleiro."

## TER 01/12. Rara pelo mundo, o Japão abriu o visto de férias-trabalho (data)
Carrossel de 6 slides, japonês (rosa-claro e carmim). Rara de mochila numa estação de trem japonesa, cenário contínuo, pés no chão, escala real (trem e catraca bem maiores que ela). Sem bandeira.
- Slide 1 (capa). Série "RARA PELO MUNDO". Título "O Japão abriu o visto de *férias-trabalho* pra brasileiros". Subtítulo "Os pedidos começam hoje, e eu já separei três frases pra primeira semana por lá."
- Slide 2 (cartão de informação). Título "Quem tem de 18 a 30 anos já pode pedir". Cartão "O visto é gratuito e permite ficar até 1 ano no Japão. O objetivo principal são as férias, e o trabalho serve pra ajudar nos custos da viagem." Rodapé "As regras completas estão no site da Embaixada do Japão no Brasil."
- Slide 3. Badge "JAPONÊS". Balão "いらっしゃいませ". Pronúncia "irasshaimase". Tradução "seja bem-vindo". Apoio "Você vai ouvir essa frase em toda loja e restaurante, e não precisa responder nada."
- Slide 4. Balão "すみません、もう一度お願いします". Pronúncia "sumimasen, mou ichido onegaishimasu". Tradução "desculpa, pode repetir, por favor?". Apoio "Essa salva o primeiro dia de trabalho, quando todo mundo fala rápido."
- Slide 5. Balão "日本語を勉強しています". Pronúncia "nihongo o benkyou shite imasu". Tradução "estou estudando japonês". Apoio "É um jeito simpático de pedir um pouco de paciência."
- Slide 6 (final). "Bora de novo?" (Mochiy). Subtítulo "Repete as três frases em voz alta, porque é assim que elas grudam." CTA "*Salva* pra treinar antes de pedir o seu visto".

Legenda
o Japão abriu uma porta nova pra quem tem de 18 a 30 anos ✈️

a partir de hoje, brasileiros podem pedir o visto de férias-trabalho, que é gratuito e permite ficar até 1 ano por lá, trabalhando pra ajudar nos custos da viagem

as regras completas estão no site da Embaixada do Japão, e as primeiras frases da viagem estão aqui no carrossel

salva pra treinar antes de pedir o seu

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #japones #workingholiday #intercambio #idiomas

Stories
- 8h Bom dia, hindi. Título "Bom dia!". Balão "चलो, शुरू करते हैं". Pronúncia "chalo, shuru karte hain". Tradução "vamos começar". Apoio "Dezembro começou hoje, e essa é a frase certa pra abrir o mês."
- 13h Rara reage (slide 1 com a mochila). "O post de hoje já está no feed. O Japão abriu o visto de férias-trabalho pra brasileiros, e as primeiras frases da viagem estão lá." CTA "Arrasta pro post".
- 19h Modo carente. "Faaala, meu jogador! O Japão abriu o visto hoje, e você ainda não treinou nem o irasshaimase comigo 👀 Vai deixar pra aprender no aeroporto, como sempre?"

## QUA 02/12. Mico da Rara T3, calma na entrevista
> ADIADO para a semana de 07 a 13/12 por decisão do Rodrigo (30/11): o rabo da Rara cai do assento nos 4 quadros. Reaproveitar o texto; regerar os quadros com o rabo totalmente atrás do encosto. Quarta 02 fica sem post, salvo novo pedido.
Carrossel capa + 4 quadros. Cenário e personagens dos quadros atuais (`semana1/grupo3_feed/tirinhas/T3/`), mas os 4 quadros são regerados com o rabo curvo para o lado, atrás das pernas, e a xícara conferida. Layout do Mico (texto branco sobre degradê escuro embaixo, na ordem da história) e balão orgânico novo só nas falas.
- Capa. Série "MICO DA RARA". Título "Calma na *entrevista*". Subtítulo "A minha primeira entrevista de emprego em inglês."
- Quadro 1 (texto). "Faltavam cinco minutos pra entrevista, e eu já estava suando."
- Quadro 2 (balão da Rara). "E se perguntarem os meus pontos fracos?"
- Quadro 3 (balão da capivara). "Respira e solta o bico. Você treinou isso a semana toda."
- Quadro 4 (texto). "Funcionou tão bem que eu quase dormi na sala de espera."

Legenda
minha primeira entrevista de emprego em inglês, e eu suando antes mesmo de entrar na sala 😅

a capivara do lado estava tão calma que parecia de férias, aí ela me ofereceu um chá e disse pra eu respirar e soltar o bico
funcionou tão bem que eu quase dormi na sala de espera

comenta aí qual pergunta de entrevista mais te trava

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #ingles #entrevistadeemprego #inglesparatrabalho #falearara

Stories
- 8h Bom dia, árabe. Título "Bom dia!". Balão "خطوة خطوة". Pronúncia "khutwa khutwa". Tradução "passo a passo". Apoio "Hoje tem entrevista no feed, e entrevista também se encara assim."
- 19h Diário da Rara (2 telas).
  - Tela 1. "No feed eu contei o mico da minha entrevista, mas faltou dizer como ela terminou."
  - Tela 2. "A pergunta dos pontos fracos veio mesmo, e eu respirei antes de responder. Amanhã o Raro chega, então me deseja sorte com a arrumação do poleiro."

## QUI 03/12. Quiz da Rara, "trabalho com vendas" em inglês
Carrossel de 6 slides, amarelo. Exercício editorial de pergunta e resposta no feed (não é sticker). O erro clássico do português ("trabalho COM") vira a pergunta.
- Slide 1 (capa). Série "QUIZ DA RARA". Título "Como se diz *trabalho com vendas* em inglês?". Botões A "I work with sales", B "I work in sales", C "I work on sales". Subtítulo "Escolhe uma letra e comenta antes de arrastar."
- Slide 2. Botão B em verde. Título "A certa é a B, I work in sales". Subtítulo "Pra falar da sua área, o inglês usa in, e não with."
- Slide 3. Título "Pra falar do seu cargo, use as". Cartão "I work as a designer" com a tradução "eu trabalho como designer".
- Slide 4. Título "E o with fica pras pessoas com quem você trabalha". Cartão "I work with clients" com a tradução "eu trabalho com clientes".
- Slide 5. Título "Nos outros idiomas, a área também tem a sua palavrinha". Badges e cartões ES "Trabajo en ventas", FR "Je travaille dans la vente", IT "Lavoro nelle vendite", DE "Ich arbeite im Vertrieb".
- Slide 6 (final). "Bora de novo?" (Mochiy). Subtítulo "Errou a letra? Faz parte, porque o português engana mesmo." CTA "*Comenta* a sua área em inglês".

Legenda
no português a gente trabalha com vendas, e é justamente aí que o inglês pega 😅

em inglês, a área vai com in, o cargo vai com as e as pessoas vão com with

comenta a letra que você escolheu antes de ver a resposta

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #ingles #inglesparatrabalho #idiomas #entrevistadeemprego

Stories
- 8h Bom dia, inglês. Título "Bom dia!". Balão "Practice makes progress". Tradução "a prática leva ao progresso". Apoio "É a versão sem pressão do practice makes perfect, porque ninguém precisa ser perfeito pra começar."
- 19h História do Raro, a estreia do primo (2 telas).
  - Tela 1. "Ooooopaaa, bão? Sou o Raro, primo da Rara, e cheguei hoje do interior. A primeira coisa que eu vi na cidade foi um robô limpando o chão, sô."
  - Tela 2. "Aí fui atrás da história da palavra. Robô vem do tcheco robota, que quer dizer trabalho forçado, e ficou famosa numa peça de teatro de 1920. Uai, até a palavra já nasceu cansada."

## SEX 04/12. Falso amigo, espanhol do trabalho
Carrossel de 6 slides, roxo. Rara num escritório, cenário contínuo, cara de quem leu o e-mail três vezes. Mesa na altura do peito dela.
- Slide 1 (capa). Série "FALSO AMIGO". Título "Espanhol do trabalho tem *pegadinha*". Subtítulo "Essas 4 palavras parecem português, mas no escritório querem dizer outra coisa."
- Slide 2. Badge "ESPANHOL". Cartão "OFICINA". Texto "Em espanhol, oficina é o escritório. Se o carro quebrar, aí você procura um taller." Destaque "OFICINA = ESCRITÓRIO".
- Slide 3. Cartão "CONTESTAR". Texto "Quando o chefe pede pra contestar el correo, ele só quer que você responda o e-mail, e não que discorde dele." Destaque "CONTESTAR = RESPONDER".
- Slide 4. Cartão "APELLIDO". Texto "No formulário, apellido é o sobrenome. O apelido que os amigos te dão, em espanhol, é apodo." Destaque "APELLIDO = SOBRENOME".
- Slide 5. Cartão "BORRAR". Texto "Borrar el archivo é apagar o arquivo, por isso pensa duas vezes antes de clicar." Destaque "BORRAR = APAGAR".
- Slide 6 (final). "Bora de novo?" (Mochiy). Subtítulo "Errou alguma? Revisa as quatro com calma, porque elas aparecem toda semana no trabalho." CTA "*Manda* pro amigo que trabalha com espanhol".

Legenda
trabalhar em espanhol parece fácil até alguém pedir pra você contestar el correo 😅

tem palavra que parece português e muda tudo no escritório, então separei 4 falsos amigos pra você passar a primeira semana sem sufoco

manda pro amigo que trabalha com espanhol

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #espanhol #falsosamigos #idiomas #espanholparatrabalho

Stories
- 8h Bom dia, espanhol. Título "Bom dia!". Balão "¡Ánimo!". Tradução "força, você consegue". Apoio "Hoje é sexta, e falta pouco pro fim de semana."
- 13h Rara reage (slide 5). "O post de hoje já está no feed, com 4 palavras do espanhol que enganam no trabalho. Eu, claro, já apaguei um arquivo inteiro achando que borrar era só manchar."
- 19h Modo carente. "Aopaaa, meu delegado! O Raro chegou ontem e já treinou três frases em espanhol comigo. E você, vai deixar o espanhol pra segunda-feira de novo? 👀"

## SÁB 05/12. Teste da Rara, qual é a sua trilha?
Carrossel de 7 slides, azul-noite. Teste de perfil editorial (não é sticker), formato de participação. Os 4 perfis são objetivos reais do app e fecham a semana que começou no Como funciona 2.
- Slide 1 (capa). Série "TESTE DA RARA". Título "Qual é a *sua trilha*?". Subtítulo "Escolhe a frase que mais parece com você e descobre por onde começar."
- Slide 2. Botões A "Tenho uma entrevista marcada e quero chegar sem travar", B "Quero falar sem travar nas reuniões do trabalho", C "Quero viajar e me virar sozinho", D "Penso em morar fora um dia".
- Slide 3. Título "A, trilha da entrevista". Subtítulo "Você treina as perguntas em voz alta antes do grande dia." Rara de blazer, sentada, rabo curvo para o lado.
- Slide 4. Título "B, trilha do trabalho". Subtítulo "As conversas seguem a sua área e o seu cargo." Rara à mesa de escritório, mesa na altura do peito.
- Slide 5. Título "C, trilha da viagem". Subtítulo "Você treina pedir, perguntar e se virar longe de casa." Rara ao lado de uma mala maior que ela.
- Slide 6. Título "D, trilha de morar fora". Subtítulo "Mercado, médico, aluguel e a vida real em outro país." Rara ao lado de uma caixa de mudança no chão.
- Slide 7 (final). Título "No app, você escolhe o objetivo e a Arara monta a trilha a partir dele". CTA "*Comenta* a sua letra".

Legenda
cada um aprende idioma por um motivo, e o seu muda a trilha inteira 🧭

entrevista, trabalho, viagem ou morar fora, a Arara monta o caminho a partir do que você quer

comenta a letra que mais parece com você

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #ingles #idiomas #intercambio #falearara

Stories
- 8h Bom dia, francês. Título "Bom dia!". Balão "Petit à petit, l'oiseau fait son nid". Tradução "pouco a pouco, o passarinho faz o ninho". Apoio "É um provérbio francês, e ele tem tudo a ver com o bando."
- 19h Diário da Rara (2 telas). Celular sempre de costas para a câmera, sem tela inventada.
  - Tela 1. "Hoje eu mostrei o app pro Raro, e ele escolheu o objetivo viajar."
  - Tela 2. "Depois do teste de nível, ele já quer treinar a conversa do aeroporto antes de voltar pro interior. E a sua trilha, qual seria? Conta lá no post de hoje."

## DOM 06/12. Sem post
Stories (2 peças, 3 telas)
- 11h Bom dia, alemão. Título "Bom dia!". Balão "Übung macht den Meister". Tradução "a prática faz o mestre". Apoio "Domingo também conta, nem que seja uma frase."
- 19h História do Raro, domingo na varanda (2 telas).
  - Tela 1. "Ooooopaaa, domingo é dia de varanda, e a da Rara tem vista pra cidade toda. Aí eu fiquei pensando de onde vem essa palavra, sô."
  - Tela 2. "Veranda, em inglês, veio do hindi, e o hindi provavelmente pegou do português varanda. Uai, a palavra deu a volta ao mundo e voltou com sotaque."

---

## Conferência de frases e fatos
- Visto do Japão conferido hoje no site oficial da Embaixada (data, idade, prazo, gratuidade, objetivo de férias).
- Japonês (irasshaimase, sumimasen mou ichido onegaishimasu, nihongo o benkyou shite imasu), hebraico (behatzlachá), hindi (chalo, shuru karte hain), árabe (khutwa khutwa), inglês (I work in, as, with; practice makes progress), espanhol (trabajo en ventas, oficina, taller, contestar, apellido, apodo, borrar, ánimo), francês (je travaille dans la vente, provérbio do ninho), italiano (lavoro nelle vendite), alemão (ich arbeite im Vertrieb, Übung macht den Meister) conferidos por mim quanto a sentido e uso comum. Sem revisão de nativo.
- História do Raro. Robô vem do tcheco robota (trabalho forçado), popularizado pela peça R.U.R. de Karel Čapek, escrita em 1920. Veranda em inglês vem do hindi, provavelmente do português varanda (Etymonline, Merriam-Webster). Reconferir as duas fontes na produção, como manda a regra da História do Raro.
- Na arte, conferir a renderização de hebraico e árabe (direita para a esquerda), hindi (devanágari) e japonês (fonte arredondada com kanji e kana).
- **Não confirmado.** As telas exatas do app para o Como funciona 2 (escolha de objetivo, teste, trilha, plano de carreira) dependem de captura atual. Se alguma tela não existir como descrita, o slide sai só com a Rara e o texto. O app não é tocado pelo OpenClaw (regra de 12/11); a captura é só leitura.

## Arte (sexta 27/11, depois do OK)
- Novas: estação de trem japonesa (4), T3 regerada (4), escritório do falso amigo (5), teste de perfil (5), Quiz (2), Diário e Raro (5 episódios de 2 telas, cerca de 10, Raro pela referência do lote 9b), poses que faltarem no Bom dia (até 2). Telas do app por captura, sem geração.
- Reaproveitadas: capa e cenário da T3, poses de recorte do Como funciona 1, acervo de expressões para o Bom dia.
- Estimativa: 30 a 34 gerações, cerca de US$ 2,05 a 2,30 (a US$ 0,068), dentro do teto de US$ 3 usado no plano de 19/11.

## Decisões pedidas
1. Aprovar o plano (textos e legendas).
2. Diário e História do Raro em 2 telas, para caber no teto de 3 stories (recomendado), ou elevar o teto nesses dias.
3. Regerar os 4 quadros da T3 por causa do rabo reto (recomendado), ou trocar a T3 por outro Mico.

## Contagem regressiva e fecho (lembrete)
Sem mudança. O fecho atual fica até 05/01. Em 06/01, com "A Rara perdeu a voz", troca para "Arara chega dia 20 de janeiro. Entre no bando pela lista de espera 🦜", só com a sua confirmação.

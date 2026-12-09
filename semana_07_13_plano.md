# Semana 07 a 13/12/2026, v1 (PROPOSTA, aguardando aprovação do Rodrigo)

> **Ajuste de 09/12/2026 (pedido do Rodrigo: "considerando os posts a partir de hoje").** A semana começa na quarta 09. Seg 07 (Aviação Civil) e Ter 08 (Mico T3) ficaram fora. O Mico T3 segue pendente (regerar os 4 quadros). A Revisão de domingo usa 4 idiomas (mandarim, sueco, italiano e coreano), uma frase de cada post, e o slide do italiano e o do aeroporto de segunda foram trocados. Nobel: texto corrigido para "a maioria dos prêmios Nobel", porque o da Paz é entregue em Oslo.


Montado na quinta 03/12 pelo arara-plano-semanal. Nada gerado e nada agendado. A produção é amanhã, sexta 04/12 às 9h, e só roda com o seu OK.

## Regras aplicadas
- Sistema de layout de 23/11 (`semana_23_29_feed/html/ds.py`), voz e coesão de 23/11, Quiz da Rara, Raro caipira com "história", bordão "Bora de novo?".
- Post às 12h (America/Sao_Paulo) todos os dias. Stories no máximo 3 telas por dia, sem enquete, sem sticker de quiz, sem caixinha, sem reels.
- Sem travessão e sem dois-pontos nas artes e legendas. Tutora feminina. Fecho de pré-lançamento em todas as legendas, sem preço.
- Rara: rosto livre de balão, pés no chão com sombra, rabo nunca reto e atrás das pernas, gerada dentro da cena, escala real, identidade conferida (sem estilo fora do modelo, sem letra inventada em placa).
- 10/12 é também Dia dos Direitos Humanos (data sensível). O post do dia segue a pauta do Nobel, sem tocar no tema e sem story temático.

## Base do plano
- **Desempenho (insights.py 14, hoje 03/12).** 5 seguidores, alcance de 8 contas em 14 dias, 2 visitas ao perfil, 0 cliques. Os 10 posts recentes ficaram entre 2 e 4 de alcance e 6 a 17 views, sem comentário. Melhor em views segue o Mico do microfone mudo (25/11, 17), depois o Como funciona 1 (24/11, 13) e o falso amigo da Black Friday (27/11, 12). O Como funciona 2 (30/11) teve 6 views. Stories ativos 0, porque os stories da semana ficaram presos na falta de crédito de imagem.
  - Leitura: Mico e falso amigo puxam mais view, e pergunta e resposta é o único formato que já trouxe comentário. Por isso a semana tem Mico (ter), Quiz (sex) e uma lista de palavras com humor (sáb). Na nossa escala o que mais pesa é alcance, e não formato (ver sugestões).
- **Tendências (trends_scan.py, hoje).** Nada em alta no Brasil ligado à Arara. Oportunidade forte de 01/12: **Brasil e China prorrogaram a isenção recíproca de visto até 31/12/2028, para estadias de até 30 dias** (conferido hoje em Agência Brasil, CNN Brasil, Panrotas e na Nota Conjunta MTur/MRE no gov.br). Vira o post de mandarim de quarta. Também em alta, o registro do shodō (caligrafia japonesa) como patrimônio da UNESCO (NHK). Ficou de fora porque a arte dependeria de letras desenhadas, o que já reprovou o post do Japão.
  - Descartados: curso de coreano do MEC (notícia de outubro e é outra plataforma de ensino), série coreana de 11/12 (não confirmei).
- **Datas dos próximos 14 dias (03 a 17/12).**
  - 07/12 Dia Internacional da Aviação Civil (ONU, página oficial conferida hoje). Ganha post específico na segunda.
  - 10/12 Entrega do Prêmio Nobel em Estocolmo (conferido hoje em NobelPrize.org). Gancho laico para o sueco, ganha post na quinta.
  - 10/12 Dia dos Direitos Humanos, data sensível, sem conteúdo temático.
  - Hanucá (04 a 12/12) e Santa Lúcia (13/12) são religiosas, fora pela regra do app.
  - **Próxima data das línguas: 18/12 (sex), Dia da Língua Árabe (ONU).** Entra no plano da semana que vem, já aviso agora. Depois vêm Natal (pendente decidir a versão laica) e Réveillon.
- **Produto conferido no app** (`devfluent-app`, git pull hoje, HEAD b77cda2 de 24/11, sem commit novo). Em `features.ts` seguem `live` o `mistakes-review` (as frases corrigidas voltam para revisar), o `glossary`, o `voice-tutor` (16 idiomas, correção explicada em português) e o `multi-language`. O texto de domingo usa só o `detail` desses itens. `rara-persona` e `raro-tutor` seguem `soon`, por isso o Raro aparece só como personagem do Diário, sem dizer que ensina no app.

## O que ficou da semana passada
- **Mico T3 (entrevista)** estava adiado para esta semana. Entra na terça, com os 4 quadros regerados e o rabo todo atrás do encosto.
- **Rara pelo mundo do Japão (visto férias-trabalho)** foi reprovado pelo estilo. Proponho não refazer, porque a notícia é de 01/12 e a semana já tem viagem na segunda e na quarta. Se você quiser manter, ele entra no lugar do domingo.
- Quiz, falso amigo e Teste da Rara estão agendados para 03, 04 e 05/12 às 12h, como combinado.

## Idiomas da semana
Feed: coreano, russo, turco, holandês, polonês e italiano (seg), inglês (ter), mandarim (qua), sueco (qui), italiano com francês, espanhol, alemão e inglês (sex), coreano (sáb), revisão multi (dom).
Bom dia: holandês, polonês, russo, turco, italiano, japonês, inglês.

## Grade
| Dia | Série | Peça | Cor | Arte |
| --- | --- | --- | --- | --- |
| Seg 07 | Rara pelo mundo | Dia da Aviação Civil, a pergunta do portão em 6 idiomas, 7 slides | azul padrão | nova (aeroporto, 3 poses no mesmo cenário) |
| Ter 08 | Mico da Rara | T3 "Calma na entrevista", capa + 4 quadros | coral | 4 quadros regerados |
| Qua 09 | Rara pelo mundo | China sem visto até 2028, 5 slides | vermelho-claro e vermelho | nova (rua com lanternas, 3 poses) |
| Qui 10 | Palavras do mundo | Dia do Nobel, 4 palavras suecas, 6 slides | azul padrão | nova (café sueco, 3 poses) |
| Sex 11 | Quiz da Rara | "Estou com fome" em italiano, 6 slides | verde menta e verde | capa + 2 poses |
| Sáb 12 | Gírias | 4 palavras coreanas de quem vê dorama, 6 slides | azul padrão | nova (sofá com TV, 3 poses) |
| Dom 13 | Revisão de domingo | 1 frase de cada dia, 6 slides | azul padrão | reaproveitada, zero geração |

Stories por dia
| Dia | 8h | 13h | 19h |
| --- | --- | --- | --- |
| Seg 07 | Bom dia holandês | | Diário (2 telas) |
| Ter 08 | Bom dia polonês | Rara reage | Modo carente |
| Qua 09 | Bom dia russo | | Diário (2 telas) |
| Qui 10 | Bom dia turco | | História do Raro (2 telas) |
| Sex 11 | Bom dia italiano | Rara reage | Modo carente |
| Sáb 12 | Bom dia japonês | | Diário (2 telas) |
| Dom 13 | Bom dia inglês (11h) | | História do Raro (2 telas) |
O "Rara reage" das 13h só sai depois do post confirmado no ar.

---

## SEG 07/12. Rara pelo mundo, Dia da Aviação Civil
Carrossel de 7 slides, azul padrão. Rara de mochila num saguão de aeroporto, cenário contínuo, pés no chão, escala real (painel de voos e portão bem maiores que ela, poltronas com assento na altura da barriga). Painel sem letras legíveis inventadas, só faixas de luz.
- Slide 1 (capa). Série "RARA PELO MUNDO". Título "Hoje é o *Dia da Aviação Civil*, e eu fui pro aeroporto". Subtítulo "Em todo aeroporto do mundo tem uma pergunta que salva a viagem, e eu aprendi ela em 6 idiomas."
- Slide 2. Título "A pergunta é Onde fica o portão de embarque?". Subtítulo "Ela serve quando o portão muda, quando o aeroporto é enorme ou quando o painel some da sua frente."
- Slide 3. Badge "COREANO". Cartão "실례지만, 탑승구가 어디예요?". Pronúncia "sillyejiman, tapseunggu-ga eodiyeyo". Badge "RUSSO". Cartão "Извините, где выход на посадку?". Pronúncia "izvinite, gde vykhod na posadku".
- Slide 4. Badge "TURCO". Cartão "Affedersiniz, biniş kapısı nerede?". Pronúncia "afe-dêr-si-niz, biníx kapâssâ nerede". Badge "HOLANDÊS". Cartão "Pardon, waar is de gate?". Pronúncia "pardón, var is de guêit".
- Slide 5. Badge "POLONÊS". Cartão "Przepraszam, gdzie jest wyjście do samolotu?". Pronúncia "pxe-prá-xam, gdjé iést víchtche do samolótu". Badge "ITALIANO". Cartão "Scusi, dov'è il gate d'imbarco?". Pronúncia "scúzi, dovê il guêit dimbárco".
- Slide 6. Título "Se a resposta vier rápida demais, tudo bem". Subtítulo "Aponte pro cartão de embarque e peça pra repetir devagar, porque ninguém quer perder o voo."
- Slide 7 (final). "Bora de novo?" (Mochiy). Subtítulo "Escolhe o idioma da sua próxima viagem e repete a pergunta em voz alta." CTA "*Salva* pra ter à mão no aeroporto".

Legenda
hoje é o Dia Internacional da Aviação Civil, e a Rara foi treinar a pergunta mais útil de qualquer aeroporto ✈️

onde fica o portão de embarque, em coreano, russo, turco, holandês, polonês e italiano, com a pronúncia do lado

salva pra ter à mão na próxima viagem

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #idiomas #viagem #intercambio #falearara

Stories
- 8h Bom dia, holandês. Título "Bom dia!". Balão "Zet 'm op!". Pronúncia "zét em op". Tradução "vai lá, você consegue". Apoio "Os holandeses falam isso pra quem vai encarar um desafio, como a sua segunda-feira."
- 19h Diário da Rara (2 telas).
  - Tela 1. "Hoje foi o Dia da Aviação Civil, e por coincidência eu levei o Raro ao aeroporto, porque ele voltou pro interior."
  - Tela 2. "Ele treinou a conversa do aeroporto a semana inteira e perguntou do portão sem travar. Já eu chorei um pouquinho na despedida, claro."

## TER 08/12. Mico da Rara T3, calma na entrevista (adiado de 02/12)
Carrossel capa + 4 quadros. Cenário e personagens dos quadros atuais (`semana1/grupo3_feed/tirinhas/T3/`), com os 4 quadros regerados e o rabo todo atrás do encosto, curvo para o lado. Layout do Mico (texto branco sobre degradê escuro embaixo, na ordem da história) e balão orgânico só nas falas. Texto e legenda iguais aos já aprovados para produção em 30/11.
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
- 8h Bom dia, polonês. Título "Bom dia!". Balão "Dasz radę!". Pronúncia "dach rádê". Tradução "você dá conta". Apoio "Hoje tem entrevista no feed, e essa frase vale pra qualquer desafio da semana."
- 13h Rara reage (quadro 4). "O post de hoje já está no feed. É o mico da minha primeira entrevista em inglês, e eu juro que a capivara estava mais calma que eu."  CTA "Arrasta pro post".
- 19h Modo carente. "Fala, mestre! Eu contei hoje o mico da minha entrevista, e você ainda não me disse qual pergunta mais te trava 👀 Vai esperar a entrevista chegar pra treinar, como sempre?"

## QUA 09/12. Rara pelo mundo, dá pra ir pra China sem visto até 2028 (tendência)
Carrossel de 5 slides, cores do mandarim (vermelho-claro e vermelho). Rara numa rua com lanternas vermelhas e barraquinhas de comida, cenário contínuo, escala real (lanternas e barracas bem maiores que ela). Sem bandeira e sem placa com letras inventadas.
- Slide 1 (capa). Série "RARA PELO MUNDO". Título "Brasileiro pode ir pra China *sem visto* até 2028". Subtítulo "A isenção foi prorrogada, e eu já separei três frases pra primeira viagem."
- Slide 2 (cartão de informação). Título "Vale pra viagens de até 30 dias". Cartão "Brasil e China prorrogaram a isenção de visto até 31 de dezembro de 2028, e ela vale nos dois sentidos." Rodapé "As regras completas estão na nota oficial do Itamaraty e do Ministério do Turismo."
- Slide 3. Badge "MANDARIM". Balão "这个多少钱？". Pronúncia "jêga duôchao tchién". Tradução "quanto custa isso?". Apoio "Na barraquinha de comida, essa frase é a primeira que você vai usar."
- Slide 4. Balão "请再说一遍". Pronúncia "tchin zái chuô í biên". Tradução "pode repetir, por favor?". Apoio "O mandarim tem tons, então pedir pra repetir é normal e ninguém estranha."
- Slide 5 (final). Balão "我在学中文". Pronúncia "uô zái chué jôngwén". Tradução "estou aprendendo chinês". Apoio "Fala isso no começo da conversa, porque as pessoas costumam falar mais devagar com você." Rodapé "Bora de novo?" (Mochiy). CTA "*Salva* pra treinar antes da viagem".

Legenda
a China continua sem pedir visto pra brasileiro, e agora até o fim de 2028 🥟

a isenção vale pra viagens de até 30 dias, e as regras completas estão na nota oficial do governo

no carrossel tem três frases em mandarim pra primeira barraquinha de comida

salva pra treinar antes da viagem

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #mandarim #chines #viagem #idiomas

Stories
- 8h Bom dia, russo. Título "Bom dia!". Balão "Всё получится!". Pronúncia "fsió paluchítsa". Tradução "vai dar tudo certo". Apoio "É o que os russos dizem pra animar alguém, e serve pra sua quarta."
- 19h Diário da Rara (2 telas).
  - Tela 1. "Hoje eu contei no feed que brasileiro pode ir pra China sem visto até 2028, e aí o Raro me ligou lá do interior."
  - Tela 2. "Ele quer saber se dá pra pedir pamonha em mandarim. Eu expliquei que a frase do quanto custa resolve metade do problema, e a outra metade é achar pamonha na China."

## QUI 10/12. Palavras do mundo, Dia do Nobel e 4 palavras suecas (data)
Carrossel de 6 slides, azul padrão. Rara num café sueco aconchegante, com xícara e um pãozinho de canela do tamanho real, mesa na altura do peito. Sem bandeira. Não falar de paz nem de direitos humanos.
- Slide 1 (capa). Série "PALAVRAS DO MUNDO". Título "Hoje o mundo olha pra *Estocolmo*". Subtítulo "Todo 10 de dezembro a maioria dos prêmios Nobel é entregue lá, então eu aproveitei pra aprender 4 palavras suecas."
- Slide 2. Badge "SUECO". Cartão "FIKA". Pronúncia "fíka". Texto "É a pausa pro café com um docinho, quase sempre acompanhada de conversa. Na Suécia, ela é sagrada no trabalho."
- Slide 3. Cartão "LAGOM". Pronúncia "lágom". Texto "Quer dizer na medida certa, nem muito nem pouco. É o jeito sueco de viver sem exagero."
- Slide 4. Cartão "SMÖRGÅSBORD". Pronúncia "smér-gos-bórd". Texto "É uma mesa farta de pratos frios e quentes, e em inglês a palavra virou sinônimo de muita variedade."
- Slide 5. Cartão "OMBUDSMAN". Pronúncia "ómbuds-man". Texto "Essa você já conhece, porque ela veio do sueco e chegou até o português. Lá ela quer dizer representante."
- Slide 6 (final). "Bora de novo?" (Mochiy). Subtítulo "Repete as quatro em voz alta, porque o sueco tem uma melodia própria." CTA "*Manda* pro amigo que vive fazendo fika no trabalho".

Legenda
hoje é dia de entrega da maioria dos prêmios Nobel, em Estocolmo, e a Rara aproveitou pra aprender sueco ☕

fika, lagom, smörgåsbord e ombudsman, essa última veio do sueco e chegou até o português

manda pro amigo que vive fazendo fika no trabalho

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #sueco #idiomas #curiosidades #falearara

Stories
- 8h Bom dia, turco. Título "Bom dia!". Balão "Kolay gelsin". Pronúncia "kolái guelsín". Tradução "que o seu trabalho seja leve". Apoio "Os turcos desejam isso a quem está trabalhando, e hoje eu desejo pra você."
- 19h História do Raro, de onde vem ombudsman (2 telas).
  - Tela 1. "Ooooopaaa, bão? A Rara postou hoje umas palavras suecas, e uma delas me deixou encucado, sô. Ombudsman é palavra sueca mesmo?"
  - Tela 2. "É sim. A Suécia criou o cargo em 1809, pra uma pessoa ouvir as reclamações do povo contra o governo. Uai, a palavra viajou o mundo e hoje até jornal brasileiro tem o seu."

## SEX 11/12. Quiz da Rara, "estou com fome" em italiano
Carrossel de 6 slides, verde menta e verde. Exercício editorial de pergunta e resposta no feed (não é sticker). Rara com cara de fome olhando um prato de macarrão, mesa na altura do peito.
- Slide 1 (capa). Série "QUIZ DA RARA". Título "Como se diz *estou com fome* em italiano?". Botões A "Sono fame", B "Ho fame", C "Sto fame". Subtítulo "Escolhe uma letra e comenta antes de arrastar."
- Slide 2. Botão B em verde. Título "A certa é a B, Ho fame". Subtítulo "Em italiano você não está com fome, você tem fome."
- Slide 3. Título "O mesmo vale pra sede, frio, calor e sono". Cartões "Ho sete" (estou com sede), "Ho freddo" (estou com frio), "Ho caldo" (estou com calor), "Ho sonno" (estou com sono).
- Slide 4. Título "O francês, o espanhol e o alemão também têm fome". Badges e cartões FR "J'ai faim", ES "Tengo hambre", DE "Ich habe Hunger".
- Slide 5. Título "Já o inglês faz do jeito dele". Cartão "I'm hungry" com a tradução "eu estou faminto". Apoio "Por isso quem fala inglês costuma errar o italiano."
- Slide 6 (final). "Bora de novo?" (Mochiy). Subtítulo "Errou a letra? Faz parte, porque o português engana mesmo." CTA "*Comenta* a letra que você escolheu".

Legenda
no português a gente está com fome, mas no italiano a fome é sua 🍝

ho fame, ho sete, ho freddo, ho caldo e ho sonno, tudo com o verbo ter

comenta a letra que você escolheu antes de ver a resposta

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #italiano #idiomas #dicasdeidiomas #falearara

Stories
- 8h Bom dia, italiano. Título "Bom dia!". Balão "Piano piano si va lontano". Pronúncia "piáno piáno si va lontáno". Tradução "devagarinho se vai longe". Apoio "É um ditado italiano, e é assim que se aprende idioma, um pouco por dia."
- 13h Rara reage (slide 1). "O Quiz de hoje já está no feed, e eu errei a primeira vez, claro. Escolhe a sua letra antes de arrastar." CTA "Arrasta pro post".
- 19h Modo carente. "Aopaaa, meu delegado! Hoje teve Quiz de italiano, e eu ainda não vi a sua letra nos comentários 👀 Vai ficar com fome de resposta até segunda?"

## SÁB 12/12. Gírias, 4 palavras do coreano que quem vê dorama já ouviu
Carrossel de 6 slides, azul padrão. Rara no sofá com uma tigela de pipoca na frente da TV (tela sem imagem reconhecível, só brilho), almofadas e sofá em escala real. Coreano digitado só nos cartões, nunca desenhado na cena.
- Slide 1 (capa). Série "GÍRIAS". Título "4 palavras do *coreano* que todo fã de dorama já ouviu". Subtítulo "Você vai reconhecer o som na hora, e agora vai saber o que quer dizer."
- Slide 2. Badge "COREANO". Cartão "대박". Pronúncia "tébak". Texto "É o nosso que demais, pra quando alguma coisa surpreende ou dá muito certo."
- Slide 3. Cartão "진짜?". Pronúncia "djindja". Texto "Quer dizer sério? ou de verdade, e aparece em toda cena de fofoca."
- Slide 4. Cartão "아이고". Pronúncia "aigô". Texto "É o suspiro de ai, ai, ai, pra cansaço, susto ou pena. Os avós dos doramas falam isso o tempo todo."
- Slide 5. Cartão "화이팅!". Pronúncia "hwaiting". Texto "Vem do inglês fighting e quer dizer força, vai lá. É a torcida que um amigo faz pro outro."
- Slide 6 (final). "Bora de novo?" (Mochiy). Subtítulo "Repete as quatro em voz alta no próximo episódio, porque assim elas grudam." CTA "*Manda* pro amigo que maratona dorama".

Legenda
se você vê dorama, já ouviu essas quatro mais vezes do que consegue contar 🍿

daebak, jinjja, aigo e hwaiting, com a pronúncia e o sentido de cada uma

manda pro amigo que maratona dorama

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #coreano #dorama #kdrama #idiomas

Stories
- 8h Bom dia, japonês. Título "Bom dia!". Balão "がんばって！". Pronúncia "ganbátte". Tradução "força, capricha". Apoio "Japonês e coreano têm cada um a sua torcida, e essa é a do Japão."
- 19h Diário da Rara (2 telas).
  - Tela 1. "Sábado é dia de dorama aqui no poleiro, e hoje eu postei as palavras coreanas que mais aparecem nas séries."
  - Tela 2. "Só que eu fiquei tão ligada no daebak e no aigo que esqueci de ler a legenda e perdi a história inteira. Amanhã eu volto o episódio, como sempre."

## DOM 13/12. Revisão de domingo, uma frase de cada dia
Carrossel de 6 slides, azul padrão. Recortes das artes da semana (sem geração nova). Liga com o recurso `mistakes-review` do app, sem prometer nada além do `detail`.
- Slide 1 (capa). Série "REVISÃO DE DOMINGO". Título "A semana teve 4 idiomas, e eu separei *uma frase* de cada dia". Subtítulo "Revisar no domingo é o que faz a frase voltar na hora certa."
- Slide 2. Badge "MANDARIM". "请再说一遍" com a pronúncia "tchin zái chuô í biên" e a tradução "pode repetir, por favor?".
- Slide 3. Badge "SUECO". "Fika" com o sentido "a pausa pro café com conversa".
- Slide 4. Badge "ITALIANO". "Ho fame" com a tradução "estou com fome".
- Slide 5. Badge "COREANO". "화이팅!" com a pronúncia "hwaiting" e o sentido "força, vai lá".
- Slide 6 (final). Título "No app, as frases que você erra voltam pra revisar no momento certo". Subtítulo "Assim o jeito certo fica na memória." CTA "*Salva* pra revisar a semana toda".

Legenda
domingo é dia de revisar, porque a frase que volta é a frase que fica 🔁

uma frase de cada post da semana, da China ao dorama

salva pra revisar a semana toda

Arara vai ser sua nova professora de idiomas. Entre no bando, em breve tem novidade 🦜

#aprenderidiomas #idiomas #ingles #estudaridiomas #falearara

Stories
- 11h Bom dia, inglês. Título "Bom dia!". Balão "One step at a time". Tradução "um passo de cada vez". Apoio "Domingo também conta, e uma frase revisada já é um passo."
- 19h História do Raro, de onde vem chá (2 telas).
  - Tela 1. "Ooooopaaa, bão? Aqui no interior a gente toma chá de tarde, e a Rara me contou que a palavra veio lá da China, sô."
  - Tela 2. "Os portugueses aprenderam chá com quem falava cantonês, e os ingleses aprenderam tea com outro dialeto chinês. Uai, a mesma folha ganhou dois nomes no caminho."

---

## Conferência de frases e fatos
- Datas conferidas hoje. 07/12 Dia Internacional da Aviação Civil (página da ONU). 10/12 entrega do Nobel em Estocolmo (NobelPrize.org). Isenção Brasil e China até 31/12/2028 para estadias de até 30 dias (Agência Brasil, CNN Brasil, Panrotas, Nota Conjunta MTur/MRE). Na produção, conferir na nota oficial se a isenção cobre turismo e negócios antes de citar finalidade; o texto atual não cita.
- Frases conferidas por mim quanto a sentido e uso comum, sem revisão de nativo. Coreano (실례지만 탑승구가 어디예요, 대박, 진짜, 아이고, 화이팅), russo (Извините где выход на посадку, Всё получится), turco (Affedersiniz biniş kapısı nerede, Kolay gelsin), holandês (Pardon waar is de gate, Zet 'm op), polonês (Przepraszam gdzie jest wyjście do samolotu, Dasz radę), italiano (Scusi dov'è il gate d'imbarco, Ho fame/sete/freddo/caldo/sonno, Piano piano si va lontano), mandarim (这个多少钱, 请再说一遍, 我在学中文), sueco (fika, lagom, smörgåsbord, ombudsman), francês (J'ai faim), espanhol (Tengo hambre), alemão (Ich habe Hunger), japonês (がんばって), inglês (I'm hungry, One step at a time).
- **A confirmar na produção.** Pronúncias aportuguesadas do polonês, turco e mandarim (aproximações, revisar a grafia uma a uma). Polonês, alternativa mais curta "Gdzie jest bramka?" se o cartão ficar longo.
- História do Raro. Ombudsman parlamentar criado na Suécia em 1809. Chá do português via cantonês/mandarim (cha) e tea do inglês via min (te). Reconferir as duas fontes na produção, como manda a regra da História do Raro.
- Na arte, conferir a renderização de coreano, russo (cirílico), polonês e turco (acentos), mandarim e japonês (fonte arredondada com hanzi, kanji e kana). Nenhuma letra desenhada pelo gerador de imagem, só texto digitado nos cartões.

## Arte (sexta 04/12, depois do OK)
- Novas: aeroporto (3), T3 regerada (4), rua da China (3), café sueco (3), Quiz italiano (2), sofá com dorama (3), Diário e Raro (4 episódios de 2 telas, cerca de 8), poses que faltarem no Bom dia (até 2). Revisão de domingo sem geração.
- Estimativa: 26 a 28 gerações, cerca de US$ 1,80 a 1,90 (a US$ 0,068), dentro do teto de US$ 3.
- **Bloqueio conhecido.** Os créditos de imagem do Google acabaram em 30/11 (HTTP 402), e foi por isso que os stories desta semana não saíram. Sem recarga ou outro provedor liberado, a produção de sexta não roda.

## Decisões pedidas
1. Aprovar o plano (textos e legendas).
2. Liberar crédito de imagem (recarga no AI Studio ou outro provedor), senão sexta só sai a Revisão de domingo.
3. Deixar o post do visto do Japão de lado (recomendado) ou encaixar no domingo.

## Contagem regressiva e fecho (lembrete)
Sem mudança. O fecho atual fica até 05/01. Em 06/01, com "A Rara perdeu a voz", troca para "Arara chega dia 20 de janeiro. Entre no bando pela lista de espera 🦜", só com a sua confirmação. A semana de 14 a 20/12 já precisa do post do Dia da Língua Árabe (18/12).

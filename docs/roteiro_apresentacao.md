# Roteiro da apresentação (leitmotiv D)

> Slides: deck "Who Flies Where?" (9 slides, em inglês). Fala em português;
> os termos técnicos ficam como nos slides quando ajuda a ligar fala e tela.
> As dicas entre colchetes são só para você.
> Tempo estimado: ~9–10 min (soma das marcações: 9 min 30 s). Ajuste se o
> professor der outro limite.
> Base: `docs/artigo.md` (versão de 13/12, com o Qi como artigo de partida).

---

## 1. Capa (≈ 30 s)

> Bom dia / boa tarde. Meu tema é o leitmotiv D: planejamento global de
> caminhos e gestão de energia em enxames de UAVs. É uma visão geral
> conceitual, curta. Não proponho um algoritmo novo. Parto do artigo proposto
> para o tema, situo esse artigo junto com três revisões numa taxonomia e uso
> a taxonomia para classificar um enxame que simulamos.

## 2. Três perguntas (≈ 1 min)

> Um enxame é útil porque os UAVs dividem o trabalho. Dividir o trabalho
> significa decidir qual UAV voa qual caminho, muitas vezes com a missão em
> andamento, e sempre com bateria limitada. Como dizem Arshid e colegas, cada
> UAV precisa "tomar decisões em tempo real enquanto coopera com os outros
> UAVs".
>
> Então faço três perguntas. Q1: como se classifica o planejamento cooperativo
> de caminhos — quem decide, quando e como? Q2: como se classificam os modelos
> de energia, e qual classe os trabalhos de planejamento usam? Q3: onde um
> enxame concreto se encaixa nessa classificação?

[Dica: a citação está em inglês no slide; se o tempo apertar, aponte para ela
em vez de traduzi-la.]

## 3. Artigo de partida — Qi et al. 2025 (≈ 1 min 30 s)

> O tema parte do artigo de Qi e colegas, de 2025, na Scientific Reports.
> Vários UAVs saem de um ponto central, visitam pontos de coleta de dados em
> altitudes diferentes e voltam. O objetivo é o menor tempo total de voo; a
> restrição é que a energia de cada UAV caiba na sua bateria.
>
> O que torna esse artigo interessante é o modelo de energia. Em vez
> de um valor fixo por metro, ele cobre cada fase de voo separadamente: a
> distância — aceleração, voo em velocidade constante e desaceleração —, a
> movimentos laterais, que é linear no ângulo, e a subida; descida não há custo.
>
> O plano é calculado antes do voo por um único otimizador: um enxame de
> partículas (PSO) com estágios inspirados no padrão de movimento de abelhas, mais
> uma busca local 2-opt.

[Dica: não entre nos resultados numéricos do algoritmo; o professor pediu para
não expandir o tema. Se perguntarem: os percentuais do resumo medem tempo de
voo, não energia.]

## 4. Quem cobre o quê, e quando (≈ 1 min)

> Para situar esse artigo, uso três revisões de acesso aberto. Beigi e
> colegas, 2022, tratam dos fatores e modelos de consumo de energia. Alam e
> colegas, 2024, de aprendizado por reforço multiagente. Arshid e colegas,
> 2025, revisam 250 trabalhos sobre projeto de trajetórias para enxames.
>
> A tabela mostra que eixo cada fonte cobre. A linha do Qi tem um asterisco:
> essa classificação é nossa — centralizado e offline, porque um único
> otimizador calcula todos os caminhos antes do voo.
>
> Lidas em ordem, as fontes vão da energia de um drone, para aprender a
> decidir em conjunto, até um planejador concreto e um mapa dos paradigmas.

## 5. Uma taxonomia em quatro eixos (≈ 1 min)

> A partir dessas fontes, montei quatro eixos. Quem decide: centralizado ou
> descentralizado; o descentralizado não tem ponto único de falha. Quando:
> offline, online ou híbrido; o online se adapta, mas precisa de "uma
> estrutura de comunicação robusta". Como: métodos tradicionais,
> bioinspirados, baseados em IA ou híbridos — todos resolvendo qual UAV visita
> qual alvo, um problema de múltiplos caixeiros-viajantes (MTSP). E com qual
> modelo de energia: linear, baseado em física ou baseado em dados.
>
> As classes de energia são um agrupamento meu a partir do texto da Beigi; ela
> não propõe uma classificação formal. Nessa taxonomia, o Qi é centralizado,
> offline, bioinspirado com busca local, e usa um modelo por componentes.

## 6. Três lacunas (≈ 1 min)

> Lendo as quatro fontes contra a taxonomia, aparecem três lacunas.
>
> G1: no projeto de trajetórias, a energia é qualitativa — Arshid rotula os
> métodos como baixo, moderado ou alto consumo — e a maioria das pesquisas
> assume energia linear. O Qi é a exceção, mas planeja offline, com um único
> otimizador. Então planejamento cooperativo online e modelagem detalhada de
> energia ainda são estudados quase sempre separados.
>
> G2: um enxame que coopera troca mensagens o tempo todo, mas nenhuma das
> quatro fontes põe um número na energia dessas mensagens. O Qi modela só o
> voo.
>
> G3: não há métrica comum para análise, então é difícil comparar os métodos.

## 7. Estudo de caso: Pub/Sub sobre o SwCore (≈ 1 min)

> Para a Q3, acredito que o cenário do T2 de swarmCore PubSub: nove UAVs em V, a
> 29 m um do outro, dando uma volta por minuto, com alcance de rádio de 30 m,
> mais quatro satélites e doze sensores no solo. As mensagens atravessam o V
> por roteamento de múltiplos saltos — esse é o SwCore — e, por cima dele, os
> UAVs publicam e assinam tópicos.
>
> Ele é descentralizado e local: o ápice segue um plano fixo, e cada um dos
> outros UAVs do Core segue o beacon do seu pai. Os caminhos são fixos, então
> offline; só o roteamento das mensagens se adapta online. Não há método de
> planejamento de caminhos nem modelo de energia de voo: só distância bruta,
> tempo em movimento e uma contagem ponderada de pacotes de rádio.

## 8. Mesmo enxame, dois modelos lineares (≈ 1 min 30 s)

> Mesmo na classe mais simples, a escolha da variável muda o quadro. Linear na
> distância: as pontas das asas voam cerca de 37,5 km em uma hora, 3,2 vezes
> mais que os UAVs perto do centro. Linear no tempo: os nove voam os mesmos
> 60 minutos, então todos parecem iguais. Os dois modelos sugeririam UAVs
> diferentes para substituir primeiro.
>
> Para decidir, é preciso um modelo que dependa da velocidade, porque os UAVs
> voam entre 3,3 e 10,4 m/s. O modelo do Qi não resolveria isso como está,
> porque assume uma única velocidade de cruzeiro. Nossa simulação não tem esse
> modelo, então isso é uma limitação, não um resultado.
>
> Sobre comunicação: de 68 a 75 por cento da carga de rádio é tráfego da
> camada de enlace, principalmente beacons, e os três UAVs que guardam a cópia
> replicada do estado carregam cerca de 15 por cento a mais que os outros UAVs
> do Core. Isso mostra onde a carga se concentra, não quantos joules ela custa.

## 9. Conclusão e direções (≈ 1 min)

> Resumindo. Q1: o planejamento cooperativo se classifica por quem decide,
> quando e como. Q2: os modelos de energia são lineares, baseados em física ou
> baseados em dados; a maioria dos trabalhos assume o linear, e o Qi é uma
> exceção, mas offline. Q3: nosso enxame é descentralizado, com caminhos fixos
> e sem modelo de energia de voo — e, mesmo assim, a escolha do modelo muda
> quais UAVs parecem mais carregados.
>
> Quatro direções: planejamento online e descentralizado com um modelo que
> dependa da velocidade; contar a energia das mensagens de cooperação; tratar
> a troca de bateria como decisão cooperativa — qual UAV sai, quando, sem
> partir o V, já que qualquer UAV que não seja ponta de asa quebra a rede ao
> sair; e uma métrica comum. É isso; fico à disposição para perguntas.

---

## Perguntas prováveis (respostas curtas)

- **Por que só 4 fontes?** Overview leve, como o professor pediu: o artigo de
  partida do tema e três revisões abertas que cobrem energia, MARL e
  trajetórias.
- **Por que o Qi é "centralizado e offline" se o artigo não diz isso?** É
  classificação nossa: um único otimizador calcula todas as rotas antes do voo.
- **Por que troca de bateria é só exemplo?** Ela toca os quatro eixos, mas
  resolvê-la exigiria um algoritmo; fica como direção futura.
- **Os números de energia são joules?** Não: distância e tempo vêm da
  geometria; rádio é contagem ponderada de pacotes (Tx = 1, Rx = 0,5).

# Artigo v2 — texto final para o template ACM (3 páginas)

> Simulado no layout medido do PDF da v1 (Times 9 pt, duas colunas): **3 páginas**, com ~8 linhas de folga na última coluna. Prévia: `artigo_v2_preview.pdf`.
> No template: título curto do cabeçalho = "Formalização e estouro de esforço em software"; inserir `resultados_v2/figura_v2.png` com a largura da coluna; conferir [2] e [5] na fonte.

---

## Formalização pela alta gestão e estouro de esforço em projetos de software*
*Um estudo observacional com três níveis de formalização na base pública SEERA*

Autores: Guilherme Braz Lourenço; João Custódio (afiliações como na v1).

\* Nota de rodapé do título: Vídeo da equipe (YouTube, não listado): [INSERIR LINK]

## RESUMO
O Termo de Abertura do Projeto (TAP) formaliza, pela alta gestão, a autorização e os requisitos de alto nível de um projeto, mas há pouca evidência empírica de sua associação com o desempenho de projetos de software. Como nenhuma base pública registra o TAP, este estudo observacional mede o grau de formalização pela alta gestão pelo número de aprovações formais entre três atos: requisitos, design e testes do sistema. Com a base pública SEERA (120 projetos de 42 organizações do Sudão), comparamos o estouro de esforço em três níveis: nenhuma aprovação (n = 55), uma (n = 43) e duas ou três (n = 22). O teste de Kruskal-Wallis, fixado em protocolo, não rejeitou H0 (H = 1,04; p = 0,596; ε² = 0,009). As medianas foram 50,0%, 60,0% e 66,7%, no sentido oposto ao previsto, e no par extremo o δ de Cliff foi −0,14 (IC 95% [−0,39; 0,12]), pouco compatível com um efeito, mesmo pequeno, a favor da formalização. Por construção da base, o estouro de esforço equivale ao de prazo. Esta é a segunda versão do estudo; a primeira, com dois grupos e estouro de custo, é relatada por transparência.

**PALAVRAS-CHAVE:** Termo de Abertura do Projeto; estouro de esforço; apoio da alta gestão; gerenciamento de projetos de software; estudo observacional

## 1 Introdução
Estouros de esforço e prazo são recorrentes em projetos de software: revisões de levantamentos indicam que 60–80% dos projetos excedem o esforço ou o prazo estimados [6], embora a magnitude dependa muito de como o estouro é medido [3]. Entre as práticas prescritas para reduzir esse risco está o TAP, documento emitido pelo patrocinador que autoriza formalmente o projeto e registra objetivos, requisitos de alto nível e recursos pré-aprovados [10]. O TAP é o primeiro de uma série de atos formais da alta gestão ao longo do projeto; saber se mais formalização se associa a menor estouro ajuda gestores a decidir onde investir em governança.

**Pergunta de pesquisa:** projetos de software com menor grau de formalização pela alta gestão apresentam maior percentual de estouro de esforço? Ela adapta a pergunta original da equipe (projetos sem TAP estouram mais o orçamento?) em dois pontos, explicados na Seção 3: a ausência de TAP virou um gradiente de três níveis, e o orçamento virou o esforço, disponível para os 120 projetos. Testamos H0: as distribuições do estouro são iguais nos três níveis, contra H1: pelo menos um nível difere. A direção esperada (menos formalização, mais estouro) é verificada pelos tamanhos de efeito par a par. O estudo é observacional, com dados secundários: os resultados são associações e não permitem conclusões causais.

## 2 Trabalhos relacionados
Dvir, Raz e Shenhar [1], com mais de cem projetos de P&D de defesa em Israel, encontraram correlação positiva entre o sucesso do projeto e o investimento na definição de requisitos e especificações, atividades que o TAP inaugura. Moløkken e Jørgensen [6] revisaram levantamentos sobre estimativa de esforço e relatam que a maioria dos projetos sofre estouros; Jørgensen e Moløkken-Østvold [3] mostram que números muito citados, como os 189% do relatório CHAOS de 1994, dependem de amostragem e definições questionáveis, o que reforça a necessidade de definir a variável de estouro com transparência. Mustafa e Osman [8] publicaram a base SEERA e relatam, de forma descritiva, que as durações reais excederam as estimadas em 86% em média; eles não testaram a relação entre o apoio da alta gestão e o estouro, lacuna explorada aqui.

## 3 Método
**Base.** *The SEERA Software Cost Estimation Dataset*, versão 1 [9], publicada no Zenodo (DOI 10.5281/zenodo.3987969, licença CC-BY 4.0, acesso em 25/11/2026). Contém 120 projetos de 42 organizações públicas e privadas do Sudão, iniciados entre 1993 e 2019 e coletados pelos autores originais com um questionário de nove páginas (jun/2019–fev/2020); 80% das respostas se apoiaram em documentação do projeto [8]. Usamos o arquivo de dados brutos.

**Variáveis.** VI (fator, 3 níveis): grau de formalização, isto é, o número de aprovações formais da alta gestão entre três sub-atributos do atributo *Top management support* (categoria *Users*): revisão e aprovação dos requisitos, revisão e aprovação do design e testes do sistema. O quarto sub-atributo, apoio moral à equipe, foi excluído por não ser um ato formal. Níveis: nenhuma (0 aprovações; n = 55), uma (n = 43) e duas ou três (n = 22); os níveis 2 e 3 foram unidos no protocolo porque o nível 2 teria só 6 projetos. VD: estouro de esforço (%) = (esforço real − esforço estimado) / esforço estimado × 100, em pessoa-hora. Na SEERA, os dois esforços são calculados como duração × equipe efetiva × horas diárias × 22, com a mesma equipe nos dois [9]; logo, a VD é igual ao estouro de duração do projeto.

**Desenho e teste.** Três grupos independentes; unidade de análise: projeto; nenhum projeto excluído. O protocolo, registrado antes da análise, fixou o teste de Kruskal-Wallis [5] (α = 0,05), escolhido pela forte assimetria do estouro de esforço já vista na v1 (máximo de 1.100%), e a ANOVA de um fator como sensibilidade [7]. Comparações par a par (Mann-Whitney bilateral com correção de Holm [2]) só seriam interpretadas se o Kruskal-Wallis rejeitasse H0. Tamanhos de efeito: ε² = H/(n − 1) e δ de Cliff por par [4], interpretado pelos limiares de Romano et al. [11] (|δ| < 0,147: desprezível; < 0,33: pequeno). Os IC de 95% foram obtidos por bootstrap percentil (10 000 reamostragens, semente 2026). Com N = 120, a ANOVA tinha poder de 0,68 para um efeito médio (f = 0,25). Análise em Python (pandas, SciPy).

**Histórico (transparência).** A v1, entregue em 01/12/2026, comparou projetos com e sem aprovação formal dos requisitos: estouro de custo como VD confirmatória (n = 64; Mann-Whitney unilateral, p = 0,105) e de esforço como exploratória (n = 120; p = 0,890). Em 03/12/2026, o professor sugeriu e autorizou refazer o estudo com pelo menos três grupos. O novo protocolo foi registrado antes de qualquer cálculo do esforço por grau de formalização, e os hashes do protocolo e do script foram gravados antes da execução. Declaramos que (i) a nova VI contém a VI da v1 como um de seus três itens, cujo resultado com o esforço já era conhecido, e (ii) antes do novo protocolo o esforço foi visto, de forma descritiva, por domínio, tipo de cliente e tipo de desenvolvimento.

## 4 Resultados preliminares
**Tabela 1: Estouro de esforço (%) por grau de formalização pela alta gestão.**

| Nível | n | Média (DP) | Mediana [Q1; Q3] | Mín; Máx | %>0 | %=0 |
|---|---|---|---|---|---|---|
| Nenhuma | 55 | 97,5 (166,0) | 50,0 [5,0; 116,7] | −33,3; 1.100,0 | 74,5 | 18,2 |
| Uma | 43 | 88,4 (95,2) | 60,0 [33,3; 100,0] | −66,7; 380,0 | 83,7 | 11,6 |
| Duas ou três | 22 | 77,9 (53,1) | 66,7 [50,0; 100,0] | 0,0; 200,0 | 90,9 | 9,1 |

**Figura 1: Estouro de esforço por grau de formalização. Caixa = Q1, mediana e Q3; losango = média; pontos = projetos; linha tracejada = 0%.** (arquivo `resultados_v2/figura_v2.png`)

**Descritiva.** O estouro é alto nos três níveis: a mediana vai de 50,0% a 66,7%, e de 74,5% a 90,9% dos projetos estouraram (Tabela 1). As medianas *crescem* com a formalização: 50,0% [IC 95% 33,3; 66,7], 60,0% [50,0; 100,0] e 66,7% [50,0; 100,0], com IC sobrepostos. As médias caem (97,5 → 88,4 → 77,9), mas a queda vem da cauda do nível nenhuma, que contém um projeto com 1.100% de estouro (Figura 1). Esse nível também concentra mais projetos com estouro exatamente 0% (18,2% contra 9,1%). Os níveis têm 25, 22 e 12 organizações; a soma (59) excede as 42 da base, então várias organizações aparecem em mais de um nível.

**Teste confirmatório.** Kruskal-Wallis: H = 1,037, gl = 2, p = 0,596, ε² = 0,009. Não rejeitamos H0 ao nível α = 0,05. A ANOVA de sensibilidade leva à mesma decisão (F = 0,193; p = 0,825; η² = 0,003). Como o omnibus não rejeitou H0, as comparações par a par não são interpretadas como testes (todos os p ajustados = 1,00).

**Tamanho de efeito.** Os δ de Cliff, previstos no protocolo, são todos negativos, isto é, opostos à direção esperada: nenhuma × uma, −0,079 (IC 95% [−0,304; 0,151]); nenhuma × duas ou três, −0,139 [−0,387; 0,116]; uma × duas ou três, −0,057 [−0,335; 0,230]. No par extremo, a probabilidade de um projeto sem aprovação estourar mais que um com duas ou três (empates contados pela metade) é 0,43, contra 0,50 se não houvesse diferença.

**Interpretação.** Os dados não sustentam H1. O limite superior do IC do par extremo (0,116) fica abaixo do limiar de efeito pequeno (0,147) [11]: os dados são compatíveis com ausência de diferença ou com diferença no sentido oposto, mas pouco compatíveis com um efeito, mesmo pequeno, a favor da formalização. Esse IC ignora a dependência entre projetos da mesma organização e provavelmente é estreito demais, por isso a conclusão é indicativa. Ao todo foram feitos um teste confirmatório, um de sensibilidade e três comparações par a par descritivas; a decisão usa apenas o Kruskal-Wallis.

## 5 Ameaças à validade
**Conclusão:** só 22 projetos no nível mais formal; muitos empates; projetos da mesma organização não são independentes, e várias organizações aparecem em mais de um nível. Mitigação: teste não paramétrico fixado antes, IC por bootstrap e relato de todos os testes. **Interna:** sem aleatorização, o resultado pode refletir organização, metodologia ou porte, e não as aprovações; também é plausível a causalidade reversa, com a alta gestão se envolvendo no design e nos testes justamente em projetos já com problemas. A VI da v1 é um dos itens da nova VI. Mitigação: estudo declarado como observacional, sem afirmação causal, e histórico relatado. **Construção:** a contagem não mede o TAP, trata as três aprovações como equivalentes e ignora quando ocorreram; a VD é igual ao estouro de duração; os dados são autorrelatados, e o excesso de estouros exatamente 0% no nível nenhuma pode indicar registro menos cuidadoso (hipótese não testada). Mitigação: fórmula da VD conferida na documentação oficial [9]. **Externa:** 42 organizações do Sudão, amostra de conveniência, projetos de 1993 a 2019; a generalização para o Brasil exige replicação [12].

## 6 Conclusão e próximos passos
Nesta base, o grau de formalização pela alta gestão não está associado ao estouro de esforço; se houver efeito a favor da formalização, ele provavelmente é desprezível, e as medianas apontam até para o sentido oposto. Somada à v1, a evidência não permite afirmar que mais formalização pela alta gestão se associe a menor estouro de esforço ou de custo. Próximos passos: uma base que registre o TAP e a data de cada aprovação, para separar a formalização planejada da reativa; um modelo com efeito aleatório de organização e ajuste por porte e metodologia; e a análise de cada aprovação separadamente, a registrar em protocolo próprio.

## DISPONIBILIDADE DE DADOS E CÓDIGO
Repositório (protocolos, scripts, resultados e registro de execução): https://github.com/Gu1br4/mceq-tap-estouro-custo, pasta v2. Base: https://doi.org/10.5281/zenodo.3987969 (acesso em 25/11/2026). Vídeo: [INSERIR LINK DO YOUTUBE (não listado)].

## DECLARAÇÃO DE USO DE INTELIGÊNCIA ARTIFICIAL
Utilizamos o assistente Claude (Anthropic), via Claude Code, nas seguintes etapas: (i) busca e avaliação da base pública e redação dos protocolos v1 e v2, incluindo a operacionalização do grau de formalização; (ii) escrita dos scripts de análise em Python (analise.py e analise_esforco.py); (iii) redação da versão inicial deste artigo, do roteiro do vídeo e dos slides; e (iv) busca das referências e conferência dos seus metadados. Todos os números e a figura foram produzidos pela execução real do código do repositório no computador da equipe, com resultados idênticos aos de uma execução prévia em ambiente de nuvem. Cada referência foi conferida pela equipe na fonte original. Os autores declaram ter revisado integralmente o conteúdo gerado e assumem total responsabilidade pela precisão, originalidade e integridade científica do trabalho.

## REFERÊNCIAS
[1] Dov Dvir, Tzvi Raz e Aaron J. Shenhar. 2003. An empirical analysis of the relationship between project planning and project success. International Journal of Project Management 21, 2 (2003), 89–95. https://doi.org/10.1016/S0263-7863(02)00012-1

[2] Sture Holm. 1979. A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics 6, 2 (1979), 65–70.

[3] Magne Jørgensen e Kjetil Moløkken-Østvold. 2006. How large are software cost overruns? A review of the 1994 CHAOS report. Information and Software Technology 48, 4 (2006), 297–301. https://doi.org/10.1016/j.infsof.2005.07.002

[4] Barbara Kitchenham, Lech Madeyski, David Budgen, Jacky Keung, Pearl Brereton, Stuart Charters, Shirley Gibbs e Amnart Pohthong. 2017. Robust statistical methods for empirical software engineering. Empirical Software Engineering 22, 2 (2017), 579–630. https://doi.org/10.1007/s10664-016-9437-5

[5] William H. Kruskal e W. Allen Wallis. 1952. Use of ranks in one-criterion variance analysis. Journal of the American Statistical Association 47, 260 (1952), 583–621. https://doi.org/10.1080/01621459.1952.10483441

[6] Kjetil Moløkken e Magne Jørgensen. 2003. A review of software surveys on software effort estimation. In Proceedings of the 2003 International Symposium on Empirical Software Engineering (ISESE 2003). IEEE Computer Society, 223–230. https://doi.org/10.1109/ISESE.2003.1237981

[7] Douglas C. Montgomery e George C. Runger. 2018. Applied Statistics and Probability for Engineers (7. ed.). Wiley, Hoboken, NJ.

[8] Emtinan I. Mustafa e Rasha Osman. 2020. SEERA: a software cost estimation dataset for constrained environments. In Proceedings of the 16th ACM International Conference on Predictive Models and Data Analytics in Software Engineering (PROMISE '20). ACM, 61–70. https://doi.org/10.1145/3416508.3417119

[9] Emtinan I. Mustafa e Rasha Osman. 2020. The SEERA Software Cost Estimation Dataset (versão 1). Zenodo. https://doi.org/10.5281/zenodo.3987969

[10] Project Management Institute. 2017. A Guide to the Project Management Body of Knowledge (PMBOK Guide) (6. ed.). Project Management Institute, Newtown Square, PA.

[11] Jeanine Romano, Jeffrey D. Kromrey, Jesse Coraggio e Jeff Skowronek. 2006. Appropriate statistics for ordinal level data: should we really be using t-test and Cohen's d for evaluating group differences on the NSSE and other surveys? In Annual Meeting of the Florida Association of Institutional Research. Cocoa Beach, FL.

[12] Claes Wohlin, Per Runeson, Martin Höst, Magnus C. Ohlsson, Björn Regnell e Anders Wesslén. 2012. Experimentation in Software Engineering. Springer, Berlin, Heidelberg. https://doi.org/10.1007/978-3-642-29044-2

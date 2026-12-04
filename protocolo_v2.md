# Protocolo do Projeto Final — versão 2 (máx. 1 página)

Rascunho: 03/12/2026, escrito **antes** de calcular o estouro de esforço por grau de formalização.
Troca de tema sugerida e autorizada pelo professor em 03/12/2026.
Aprovado pela equipe em: 03/12/2026

| Campo | Conteúdo |
|---|---|
| **EQUIPE / MEMBROS** | Guilherme Braz Lourenço; João Custódio |
| **PROBLEMA (lacuna)** | O Termo de Abertura do Projeto (TAP) formaliza, pela alta gestão, a autorização e os requisitos de alto nível do projeto (PMI, 2017). Há pouca evidência empírica de que a formalização pela alta gestão esteja associada ao estouro de esforço em projetos de software. |
| **PERGUNTA** | Projetos de software com menor grau de formalização pela alta gestão apresentam maior percentual de estouro de esforço? |
| **H0** | As distribuições do estouro de esforço são iguais nos três níveis de formalização (equivalente, para a ANOVA: μ_nenhuma = μ_uma = μ_duas+) |
| **H1** ☐ unilateral ☒ bilateral (omnibus) | Pelo menos um nível difere dos demais. A direção esperada (menos formalização → mais estouro) é avaliada nas comparações par a par. |
| **VI (fator) e níveis** | Grau de formalização = número de aprovações formais da alta gestão entre os 3 sub-atributos de *Top management support* da SEERA: revisão e aprovação dos requisitos, revisão e aprovação do design, testes do sistema. **Nenhuma (n = 55)**, **uma (n = 43)**, **duas ou três (n = 22)**. O sub-atributo "apoio moral à equipe" fica de fora por não ser um ato formal. Os níveis 2 e 3 foram unidos porque o nível 2 teria só 6 projetos. |
| **VD e unidade** | Estouro de esforço (%) = (esforço real − esforço estimado) / esforço estimado × 100 (pessoa-hora) |
| **CONTROLE / MODERADORA** | Nenhum controle no teste confirmatório. Organização, metodologia e tipo de desenvolvimento são discutidos como confundidores. |
| **O QUE MUDOU EM RELAÇÃO À VERSÃO 1** | A v1 (entregue em 01/12) comparou 2 grupos (com × sem aprovação dos requisitos), com o estouro de **custo** como VD confirmatória (64 projetos; p = 0,105) e o de **esforço** como exploratória (120 projetos; p = 0,890). A pedido do professor, a v2 usa ≥ 3 grupos e o estouro de esforço, disponível para os 120 projetos. **Declaração:** a nova VI contém a VI antiga como um de seus 3 itens, então o resultado do esforço para aquele item isolado já era conhecido. Antes deste protocolo também foram vistos, de forma descritiva, o esforço por domínio, cliente e tipo de desenvolvimento. O esforço por grau de formalização **não** foi examinado. |
| **BASE ESCOLHIDA** | *The SEERA Software Cost Estimation Dataset*, v1, Zenodo, DOI 10.5281/zenodo.3987969, licença CC-BY 4.0, acesso em 25/11/2026. Arquivo: "SEERA dataset original raw data.xlsx". |
| **JUSTIFICATIVA DA BASE** | Proveniência: artigo associado (Mustafa e Osman, PROMISE 2020) e DOI. Documentação: PDFs de códigos e fórmulas. Licença: CC-BY. Tamanho: 120 projetos, todos com esforço estimado e real. Medição: questionário dos autores, 80% das respostas apoiadas em documentação do projeto. |
| **TIPO DE ESTUDO** | ☐ experimento publicado ☒ observacional (sem afirmações causais) |
| **DESENHO** | ☒ k tratamentos (k = 3), grupos independentes |
| **UNIDADE DE ANÁLISE e n** | Projeto; n = 55 / 43 / 22 (total 120). Poder aproximado (ANOVA, α = 0,05): 0,68 para f = 0,25; 0,84 para f = 0,30. |
| **TESTE PREVISTO, α** | **Kruskal-Wallis**, α = 0,05. Justificativa decidida antes da análise: a v1 já mostrou que o estouro de esforço é fortemente assimétrico (DP de 151,8% no grupo sem aprovação; máximo de 1.100%). |
| **TESTE ALTERNATIVO / SENSIBILIDADE** | ANOVA de um fator, relatada só como sensibilidade. Se o Kruskal-Wallis rejeitar H0: comparações par a par com Mann-Whitney bilateral e correção de Holm (3 comparações). |
| **TAMANHO DE EFEITO E IC** | ε² do Kruskal-Wallis (= H / (n − 1)); δ de Cliff em cada par, com IC 95% por bootstrap; mediana de cada grupo com IC 95% por bootstrap (10.000 reamostragens, semente 2026). η² da ANOVA na sensibilidade. |
| **AMEAÇAS À VALIDADE INICIAIS** | **Conclusão:** projetos da mesma organização não são independentes; muitos empates; grupo de 22 projetos. **Interna:** observacional; confundimento por organização, metodologia e porte. **Construção:** a contagem trata as 3 aprovações como equivalentes e não mede o TAP diretamente; na SEERA, o esforço real e o estimado usam a mesma composição de equipe, então o estouro de esforço equivale ao de prazo. **Externa:** 42 organizações do Sudão, 1993–2019. |

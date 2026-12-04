# v2 — Grau de formalização × estouro de esforço (SEERA)

**Pergunta:** projetos de software com menor grau de formalização pela alta gestão apresentam maior percentual de estouro de esforço?
**Tipo de estudo:** observacional. Os resultados indicam associação, não causa.

| Arquivo | O que é |
|---|---|
| `protocolo_v2.md` | plano registrado **antes** da análise. Aprovar e datar antes de rodar |
| `analise_esforco.py` | lê o xlsx bruto da SEERA e gera `resultados_v2/` |
| `artigo_v2.md` | texto final para o template ACM (3 páginas na simulação) |
| `artigo_v2_preview.pdf` / `.docx` | prévia do layout (Times 9 pt, duas colunas, medido no PDF da v1) |
| `roteiro_video_v2.md` | roteiro do vídeo (12 slides, 5 seções), com tempos, divisão de falas e perguntas prováveis |
| `registro_execucao.txt` | hashes do protocolo e do script gravados antes da execução |
| `slides/slides_v2.pdf` | os 12 slides da apresentação (1920×1080), na ordem: contextualização → exploratória → testes → análise estatística → conclusão |
| `slides/slides_v2.pptx` | os mesmos 12 slides em PowerPoint editável, com as notas do apresentador e as 5 seções (fontes Cambria e Calibri) |
| `slides/falas_guilherme.md` | texto corrido das falas do Guilherme nos slides 6, 7, 10 e 12 |
| `slides/notas_apresentador.md` | o que falar em cada slide, com quem fala e o tempo-alvo; ★ marca os slides prioritários |

**Slides editáveis (online):** https://claude.ai/artifact/T2jad7ubjdQY187aVR1mwo. O link é privado e só abre depois que o Guilherme compartilhar pelo menu *Share* da página. Lá dá para baixar em .pptx ou PDF.

## Por onde começar
1. `roteiro_video_v2.md`: estrutura do vídeo, tempos e perguntas da arguição.
2. `slides/slides_v2.pdf` junto com `slides/notas_apresentador.md`: o que aparece e o que se fala.
3. `resultados_v2/resultados_v2.txt`: de onde sai cada número falado.
4. `artigo_v2.md`: o texto do artigo.

## Como rodar
```bash
pip install -r requirements.txt
python analise_esforco.py "SEERA dataset original raw data.xlsx"
```
Saídas: `resultados_v2/resultados_v2.txt`, `descritiva_v2.csv`, `figura_v2.png` (artigo) e `figura_v2_slides.png` (slides). Semente: `numpy.random.default_rng(2026)`.

Base: SEERA v1, Zenodo, DOI 10.5281/zenodo.3987969 (CC-BY 4.0, acesso em 25/11/2026).

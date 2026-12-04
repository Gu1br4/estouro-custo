"""
Projeto Final MCEQ - versao 2: grau de formalizacao x estouro de esforco (SEERA)

Pergunta (ver protocolo_v2.md): projetos de software com menor grau de
formalizacao pela alta gestao apresentam maior percentual de estouro de esforco?

Estudo OBSERVACIONAL: os resultados indicam associacao, nao causa.

Uso:
    python analise_esforco.py "SEERA dataset original raw data.xlsx"

Tudo o que esta marcado como "PROTOCOLO" foi fixado ANTES de olhar o estouro de
esforco por grau de formalizacao.
"""

import sys
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

# ----------------------------- PROTOCOLO ----------------------------------
ALPHA = 0.05
SEED = 2026
N_BOOT = 10_000
# VI: numero de aprovacoes formais da alta gestao (aba "Users" da SEERA)
#   col 1 = Review and approval of the requirements
#   col 2 = Review and approval of the design
#   col 3 = System testing (functional and non-functional requirements)
#   (col 4 = Moral support NAO entra: nao e ato formal)
ITENS = {1: "req", 2: "design", 3: "testes"}
NIVEIS = ["Nenhuma", "Uma", "Duas ou três"]   # 0 | 1 | 2-3 aprovacoes
# VD: estouro de esforco (%) = (Actual effort - Estimated effort) / Estimated * 100
# Teste confirmatorio: Kruskal-Wallis (omnibus, alfa = 0,05)
# Sensibilidade: ANOVA de um fator
# Post-hoc (so se o Kruskal-Wallis rejeitar H0): Mann-Whitney bilateral + Holm
# --------------------------------------------------------------------------

SAIDA = Path("resultados_v2")
CORES = {"Nenhuma": "#f47230", "Uma": "#8a8a8a", "Duas ou três": "#257de0"}
MARCADORES = {"Nenhuma": "s", "Uma": "^", "Duas ou três": "o"}
TEXTO, TEXTO2, GRADE = "#191919", "#666666", "#e6e6e6"


def ler_aba(arquivo, aba, colunas, nomes):
    df = pd.read_excel(arquivo, sheet_name=aba, header=None).iloc[2:, colunas]
    df.columns = nomes
    df = df[pd.to_numeric(df["ProjID"], errors="coerce").notna()].copy()
    df["ProjID"] = df["ProjID"].astype(int)
    return df


def como_bool(s):
    """Aceita True/False do Excel e tambem texto 'True'/'False'."""
    return s.map(lambda v: str(v).strip().lower() in {"true", "1", "yes", "sim"})


def carregar(arquivo):
    bruto = pd.read_excel(arquivo, sheet_name=0, header=None)
    d = bruto.iloc[2:].copy()
    d.columns = [str(c).strip() for c in bruto.iloc[1]]
    d = d[pd.to_numeric(d["ProjID"], errors="coerce").notna()].copy()
    d["ProjID"] = d["ProjID"].astype(int)

    users = ler_aba(arquivo, "Users", [0, *ITENS], ["ProjID", *ITENS.values()])
    for c in ITENS.values():
        users[c] = como_bool(users[c])
    users["n_aprov"] = users[list(ITENS.values())].sum(axis=1)

    d = d.merge(users, on="ProjID", how="inner")
    est = pd.to_numeric(d["Estimated effort"], errors="coerce")
    real = pd.to_numeric(d["Actual effort"], errors="coerce")
    ok = est.notna() & real.notna() & (est > 0)
    log = [f"Projetos na aba principal com aba Users: {len(d)}",
           f"Excluidos por esforco ausente ou estimado <= 0: {int((~ok).sum())}"]
    d = d[ok].copy()
    d["estouro"] = (real[ok] - est[ok]) / est[ok] * 100
    d["nivel"] = pd.Categorical(
        np.select([d["n_aprov"] == 0, d["n_aprov"] == 1], NIVEIS[:2], NIVEIS[2]),
        categories=NIVEIS, ordered=True)
    log.append(f"Projetos analisados: {len(d)}")
    log.append("Contagem de aprovacoes (0/1/2/3): "
               + str(d["n_aprov"].value_counts().sort_index().to_dict()))
    return d, log


def descritiva(d):
    g = d.groupby("nivel", observed=False)["estouro"]
    tab = pd.DataFrame({
        "n": g.size(),
        "media": g.mean(),
        "dp": g.std(ddof=1),
        "mediana": g.median(),
        "Q1": g.quantile(0.25),
        "Q3": g.quantile(0.75),
        "min": g.min(),
        "max": g.max(),
        "pct_estouro>0": g.apply(lambda s: (s > 0).mean() * 100),
        "pct_exatamente_0": g.apply(lambda s: np.isclose(s, 0).mean() * 100),
        "n_organizacoes": d.groupby("nivel", observed=False)["Organization id"].nunique(),
    })
    return tab.round(2)


def boot_mediana(x, rng, n_boot=N_BOOT):
    idx = rng.integers(0, len(x), (n_boot, len(x)))
    return np.quantile(np.median(x[idx], axis=1), [0.025, 0.975])


def cliff(x, y):
    """delta de Cliff = P(X > Y) - P(X < Y)."""
    dif = np.subtract.outer(x, y)
    return (np.sign(dif)).mean()


def boot_cliff(x, y, rng, n_boot=N_BOOT):
    vals = np.empty(n_boot)
    for i in range(n_boot):
        vals[i] = cliff(rng.choice(x, len(x)), rng.choice(y, len(y)))
    return np.quantile(vals, [0.025, 0.975])


def holm(pvals):
    """Correcao de Holm (1979); devolve p ajustados na ordem original."""
    p = np.asarray(pvals, dtype=float)
    ordem = np.argsort(p)
    m = len(p)
    ajust = np.empty(m)
    acum = 0.0
    for pos, i in enumerate(ordem):
        acum = max(acum, (m - pos) * p[i])
        ajust[i] = min(1.0, acum)
    return ajust


FORMATOS = {
    # empilhada para caber em uma coluna do template ACM (3,33 pol.)
    "artigo": dict(grade=(2, 1), tamanho=(3.4, 4.8), fonte=7, titulo=7.5, ponto=7, pad=dict(h_pad=0.8)),
    # lado a lado, para slide 16:9
    "slides": dict(grade=(1, 2), tamanho=(12, 5), fonte=13, titulo=14, ponto=22, pad=dict(w_pad=2.5)),
}


def figura(d, caminho, formato="artigo"):
    f = FORMATOS[formato]
    dados = [d.loc[d["nivel"] == n, "estouro"].to_numpy() for n in NIVEIS]
    todos = np.concatenate(dados)
    teto = np.percentile(todos, 95)
    fora = int((todos > teto).sum())
    rng = np.random.default_rng(SEED)
    jitter = [rng.uniform(-0.15, 0.15, len(x)) for x in dados]  # mesmo nos 2 paineis

    fig, axes = plt.subplots(*f["grade"], figsize=f["tamanho"])
    titulos = ["(a) Todos os projetos",
               f"(b) Zoom até o P95 ({fora} projetos acima ficam fora)"]
    for ax, titulo in zip(axes, titulos):
        bp = ax.boxplot(dados, showmeans=True, showfliers=False, widths=0.5,
                        medianprops=dict(color=TEXTO, linewidth=1.4),
                        meanprops=dict(marker="D", markerfacecolor="white",
                                       markeredgecolor=TEXTO, markersize=5),
                        boxprops=dict(color=TEXTO2), whiskerprops=dict(color=TEXTO2),
                        capprops=dict(color=TEXTO2))
        for i, (n, x, j) in enumerate(zip(NIVEIS, dados, jitter), start=1):
            ax.scatter(i + j, x, s=f["ponto"], alpha=0.55,
                       color=CORES[n], marker=MARCADORES[n], linewidths=0, zorder=3)
        ax.axhline(0, linestyle="--", linewidth=0.8, color=TEXTO2)
        ax.set_xticks(range(1, 4), [f"{n}\nn = {len(x)}" for n, x in zip(NIVEIS, dados)],
                      fontsize=f["fonte"], color=TEXTO)
        ax.set_ylabel("Estouro de esforço (%)", fontsize=f["fonte"], color=TEXTO)
        ax.set_title(titulo, fontsize=f["titulo"], color=TEXTO, loc="left")
        ax.grid(axis="y", color=GRADE, linewidth=0.8)
        ax.set_axisbelow(True)
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
        ax.tick_params(colors=TEXTO2, labelsize=f["fonte"])
    lo = min(todos.min(), 0)
    axes[1].set_ylim(lo - 0.05 * (teto - lo), teto * 1.05)
    for ax in (axes if formato == "slides" else axes[1:]):
        ax.set_xlabel("Aprovações formais da alta gestão (de 3)", fontsize=f["fonte"], color=TEXTO)
    fig.tight_layout(**f["pad"])
    fig.savefig(caminho, dpi=200)
    plt.close(fig)


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Uso: python analise_esforco.py "SEERA dataset original raw data.xlsx"')
    SAIDA.mkdir(exist_ok=True)
    rng = np.random.default_rng(SEED)

    d, log = carregar(sys.argv[1])
    grupos = {n: d.loc[d["nivel"] == n, "estouro"].to_numpy() for n in NIVEIS}
    if min(len(x) for x in grupos.values()) < 5:
        raise SystemExit("Algum nivel tem menos de 5 projetos; conferir a leitura da aba Users.")

    tab = descritiva(d)
    ic_med = {n: boot_mediana(x, rng) for n, x in grupos.items()}
    tab["mediana_IC95_inf"] = [round(ic_med[n][0], 2) for n in NIVEIS]
    tab["mediana_IC95_sup"] = [round(ic_med[n][1], 2) for n in NIVEIS]
    tab.to_csv(SAIDA / "descritiva_v2.csv")
    figura(d, SAIDA / "figura_v2.png", "artigo")
    figura(d, SAIDA / "figura_v2_slides.png", "slides")

    # Confirmatorio
    kw = stats.kruskal(*grupos.values())
    n_total = len(d)
    eps2 = kw.statistic / (n_total - 1)
    decisao = "rejeita H0" if kw.pvalue < ALPHA else "nao rejeita H0"

    # Sensibilidade
    an = stats.f_oneway(*grupos.values())
    media_geral = d["estouro"].mean()
    ss_entre = sum(len(x) * (x.mean() - media_geral) ** 2 for x in grupos.values())
    ss_total = ((d["estouro"] - media_geral) ** 2).sum()
    eta2 = ss_entre / ss_total

    # Pares (calculados sempre; interpretados so se o omnibus rejeitar)
    pares = list(combinations(NIVEIS, 2))
    mw = [stats.mannwhitneyu(grupos[a], grupos[b], alternative="two-sided") for a, b in pares]
    p_holm = holm([r.pvalue for r in mw])
    linhas_pares = []
    for (a, b), r, ph in zip(pares, mw, p_holm):
        dl = cliff(grupos[a], grupos[b])
        ic = boot_cliff(grupos[a], grupos[b], rng)
        linhas_pares.append(
            f"    {a:>13} x {b:<13} U = {r.statistic:8.1f}  p = {r.pvalue:.4f}  "
            f"p_Holm = {ph:.4f}  delta de Cliff = {dl:+.3f} [IC95 {ic[0]:+.3f}; {ic[1]:+.3f}]")

    linhas = [
        "=" * 78, "LEITURA DOS DADOS", "=" * 78, *log, "",
        "=" * 78, "ESTATISTICA DESCRITIVA (estouro de esforco, %)", "=" * 78,
        tab.to_string(), "",
        "=" * 78, "CONFIRMATORIO (fixado no protocolo_v2)", "=" * 78,
        f"Kruskal-Wallis: H = {kw.statistic:.3f}, gl = 2, p = {kw.pvalue:.4f}",
        f"epsilon^2 = H/(n-1) = {eps2:.3f}",
        f"alfa = {ALPHA} -> {decisao}", "",
        "=" * 78, "SENSIBILIDADE", "=" * 78,
        f"ANOVA de um fator: F = {an.statistic:.3f}, p = {an.pvalue:.4f}, eta^2 = {eta2:.3f}", "",
        "=" * 78, "COMPARACOES PAR A PAR (Mann-Whitney bilateral, correcao de Holm)", "=" * 78,
        ("Kruskal-Wallis rejeitou H0: interpretar os pares abaixo."
         if kw.pvalue < ALPHA else
         "Kruskal-Wallis NAO rejeitou H0: os pares abaixo sao so descritivos, nao interpretar."),
        "delta de Cliff > 0 => o primeiro grupo do par tende a ter estouro MAIOR.",
        *linhas_pares, "",
        "Lembretes: estudo observacional; projetos da mesma organizacao nao sao independentes;",
        "Kruskal-Wallis testa se algum grupo tende a valores maiores, nao igualdade de medianas.",
    ]
    texto = "\n".join(linhas)
    (SAIDA / "resultados_v2.txt").write_text(texto + "\n", encoding="utf-8")
    print(texto)
    print(f"\nArquivos gerados em {SAIDA.resolve()}")


if __name__ == "__main__":
    main()

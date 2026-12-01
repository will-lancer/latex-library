#!/usr/bin/env python3
"""Regression checks for corrected Volume II source and exercise copies."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXERCISE = ROOT.parent / "weinberg_vol2_exercises"

CHECKS = (
    ("chapter15/sec157.tex", "Greens functions", "Green's functions"),
    ("chapter16/sec161.tex", "vacuum vacuum amplitude", "vacuum amplitude"),
    ("chapter16/sec161.tex", r"\Phi^r(x){\InKet{\Omega}}_{J=0}", r"\Phi^r(y){\InKet{\Omega}}_{J=0}"),
    ("chapter16/sec162.tex", r"p^2+\mu(\phi_0)", r"p^2+\mu^2(\phi_0)"),
    ("chapter16/sec163.tex", "nonpositive second derivative", "nonnegative second derivative"),
    ("chapter17/sec173.tex", r"F(t)=gtF_1", r"F(t)=\hbar tF_1"),
    ("chapter18/sec185.tex", r"T-T_0", r"T-T_c"),
    ("chapter18/sec185.tex", r"O\bigl(g_4(\mu)\bigr)", r"O\bigl(g_4^2(\mu)\bigr)"),
    ("chapter18/sec185.tex", "powers of 1", r"powers of $\epsilon$"),
    ("chapter18/sec187.tex", "it for the first time opened", "for the first time it opened"),
    ("chapter19/sec194.tex", "This symmetry if exact", "This symmetry, if exact"),
    ("chapter19/sec196.tex", r"\sum_r\mathcal D_{rs}(h)\xi_s", r"\sum_s\mathcal D_{rs}(h)\xi_s"),
    ("chapter19/sec196.tex", r"h\bigl(\xi(x)\bigr)", r"h\bigl(\xi(x),g\bigr)"),
    ("chapter19/sec196.tex", "a linear combinations", "a linear combination"),
    ("chapter19/sec198.tex", r"0\geq s\geq1", r"0\leq s\leq1"),
    ("chapter19/backmatter.tex", "hep-ph/-9602366", "hep-ph/9602366"),
    ("chapter20/sec206.tex", "yielding a electron", "yielding an electron"),
    ("chapter20/backmatter.tex", "B126}, 298 (1972)", "B126}, 298 (1977)"),
    ("chapter21/sec213.tex", "an hadronic current", "a hadronic current"),
    ("chapter21/sec214.tex", r"\hyperref[sec:19.5]{Section 19.5}, in this case", r"\hyperref[sec:19.6]{Section 19.6}, in this case"),
    ("chapter21/sec215.tex", "couplings is measured", "couplings are measured"),
    ("chapter21/sec215.tex", "As emphasized in Chapter 19", "As emphasized in Chapter 18"),
    ("chapter21/appendix.tex", r"\sum_i\phi_rx_r", r"\sum_r\phi_rx_r"),
    ("chapter22/sec222.tex", r"\hyperref[eq:22.2.1]{Eq.~(22.2.1)}", r"\hyperref[eq:22.1.1]{Eq.~(22.1.1)}"),
    ("chapter22/sec222.tex", "(22.12.13)", "(22.2.13)"),
    ("chapter22/sec222.tex", "orthornormal", "orthonormal"),
    ("chapter22/sec222.tex", "Eq.~(2.2.44)", "Eq.~(22.2.44)"),
    ("chapter22/sec222.tex", r"\varphi_u^\dagger(x)\varphi_v(x)", r"\varphi_v^\dagger(x)\varphi_v(x)"),
    ("chapter22/sec227.tex", r"\int_0^t\dd t", r"\int_0^1\dd t"),
    ("chapter22/sec227.tex", "form.We", "form. We"),
    ("chapter22/sec227.tex", "zerofor", "zero for"),
    ("chapter22/sec227.tex", "0$and", "0$ and"),
    ("chapter22/sec227.tex", r"z^\mu$of", r"z^\mu$ of"),
    ("chapter22/sec227.tex", "haveshown", "have shown"),
    ("chapter23/introduction.tex", "such as as magnetic", "such as magnetic"),
    ("chapter18/sec187.tex", r"n_f-\frac{325}{27}n_f^2", r"n_f+\frac{325}{27}n_f^2"),
    ("chapter18/sec187.tex", r"\frac{8\beta_2\beta_0}{\beta_1^2}", r"\frac{\beta_2\beta_0}{8\beta_1^2}"),
    ("chapter19/sec1910.tex", "{2F_\\pi\\sqrt{F_\\pi^2+2F_\\zeta^2}}", "{F_\\pi\\sqrt{F_\\pi^2+2F_\\zeta^2}}"),
    ("chapter21/sec211.tex", "S_{CD,BD}", "S_{CD,AB}"),
    ("chapter23/sec238.tex", r"\approx M^{-4}\exp(-B)", r"\approx M^4\exp(-B)"),
    ("chapter23/sec232.tex", "the the homotopy", "the homotopy"),
    ("chapter19/sec199.tex", "general Greens function", "general Green's function"),
    ("chapter19/sec199.tex", "other Greens functions", "other Green's functions"),
    ("chapter19/sec199.tex", "coordinate-space Greens functions", "coordinate-space Green's functions"),
    ("chapter20/sec201.tex", "a Greens function for local operators", "a Green's function for local operators"),
    ("chapter20/sec203.tex", r"a Greens function $\Gamma", r"a Green's function $\Gamma"),
    ("chapter17/backmatter.tex", r"\textbf{D51}, R143 ", r"\textbf{D51}, R1435 "),
    ("chapter19/backmatter.tex", r"J. Goldstone. \emph{Nuovo Cimento} \textbf{9}", r"J. Goldstone, \emph{Nuovo Cimento} \textbf{19}"),
    ("chapter19/backmatter.tex", r"\textbf{143}, 1302 (1965)", r"\textbf{143}, 1302 (1966)"),
    ("chapter20/backmatter.tex", r"\textbf{B250}, 327 (1995)", r"\textbf{B250}, 327 (1985)"),
    ("chapter20/backmatter.tex", r"\textbf{76B}, 109", r"\textbf{69B}, 109"),
    ("chapter21/backmatter.tex", r"\emph{Nuovo Cimento} \textbf{9}, 154", r"\emph{Nuovo Cimento} \textbf{19}, 154"),
    ("chapter21/backmatter.tex", r"\textbf{D7}, 1049 (1972)", r"\textbf{D7}, 1049 (1973)"),
    ("chapter21/backmatter.tex", r"\textbf{51}, 288 (1937)", r"\textbf{51}, 289 (1937)"),
    ("chapter21/backmatter.tex", r"\textbf{98}, 101 (1955)", r"\textbf{98}, 1501 (1955)"),
    ("chapter21/backmatter.tex", "35 (1992)", "35 (1993)"),
    ("chapter21/backmatter.tex", r"Susskind, \emph{Phys. Rev.} \textbf{D19}", r"Susskind, \emph{Phys. Rev.} \textbf{D20}"),
    ("chapter21/backmatter.tex", r"\textbf{B15}, 237", r"\textbf{B155}, 237"),
    ("chapter21/backmatter.tex", "H. Furstmann", r'H. F\"urstenau'),
    ("chapter22/backmatter.tex", r"\textbf{72}, 415 (1949)", r"\textbf{72}, 415 (1947)"),
    ("chapter22/backmatter.tex", r"\textbf{45}, 1000 (1980)", r"\textbf{45}, 100 (1980)"),
    ("chapter23/backmatter.tex", r"(1975);" "\n" r"\textbf{D13}, 819", "F. A. Bais and J. R. Primack,"),
)


def read(edition: Path, relative: str) -> str:
    source = (edition / "latex" / "chapters" / relative).read_text(encoding="utf-8")
    return "\n".join(
        line for line in source.splitlines() if not line.lstrip().startswith("%")
    )


failures: list[str] = []
for relative, bad, good in CHECKS:
    for edition in (ROOT, EXERCISE):
        text = read(edition, relative)
        if bad in text:
            failures.append(f"stale text in {edition.name}/{relative}: {bad}")
        if good not in text:
            failures.append(f"missing correction in {edition.name}/{relative}: {good}")

prompt = (
    EXERCISE / "latex/exercises/chapter20/weinberg-exercises.tex"
).read_text(encoding="utf-8")
for required in (r"\sum_N\delta^4(p-p_N)", r"\ket{N}"):
    if required not in prompt:
        failures.append(f"missing Chapter 20 exercise correction: {required}")

canonical_175 = read(ROOT, "chapter17/sec175.tex")
exercise_175 = read(EXERCISE, "chapter17/sec175.tex")
corrupt = r"&-\left[\mathcal M_0^A(q)^{-1}\mathcal M_1^A(q)\right]^2"
product = (
    r"\left[\mathcal M_0^A(q)^{-1}\mathcal M_1^A(q)\right]^2"
    "\n"
    r"\mathcal M_0^A(q)^{-1}\mathcal M_2^A(q)\right\}"
)
for name, text in (("canonical", canonical_175), ("exercise", exercise_175)):
    if corrupt in text or product not in text:
        failures.append(f"Chapter 17.5 {name} trace is not the original product form")

if failures:
    raise SystemExit("\n".join(failures))

print(f"Volume II errata regression checks passed ({len(CHECKS) * 2 + 4} assertions).")

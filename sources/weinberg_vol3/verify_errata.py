#!/usr/bin/env python3
"""Regression checks for Volume III reference-list and author-index corrections."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
EDITIONS = (
    ROOT,
    ROOT.parent / "weinberg_vol3_exercises",
    ROOT.parent / "weinberg_vol3_two_component",
)

CHECKS = (
    ("chapters/chapter26/backmatter.tex", r"B\textbf{70}, 13 (1974)", r"B\textbf{70}, 39 (1974)"),
    ("chapters/chapter27/backmatter.tex", r"\textit{Prob. Theor. Phys.} \textbf{67}, 67", r"\textit{Prog. Theor. Phys.} \textbf{67}, 1877"),
    ("chapters/chapter27/backmatter.tex", "M.~Sohnius, and J.~Scherk", "M.~Sohnius, and J.~Wess"),
    ("chapters/chapter27/backmatter.tex", r"B\textbf{113}, 77 (1977)", r"B\textbf{133}, 275 (1978)"),
    ("chapters/chapter27/backmatter.tex", r"\textit{Nucl. Phys.} B\textbf{113}, 77", r"\textit{Nucl. Phys.} B\textbf{121}, 77"),
    ("chapters/chapter27/backmatter.tex", r"B\textbf{113}, 127", r"B\textbf{173}, 127"),
    ("chapters/chapter27/backmatter.tex", "A.~Halperin", "A.~Galperin"),
    ("chapters/chapter27/backmatter.tex", r"\textit{Prima JETP}", r"\textit{Pis'ma Zh. Eksp. Teor. Fiz.}"),
    ("chapters/chapter27/backmatter.tex", r"D\textbf{11}, 2227 (1974)", r"D\textbf{11}, 2227 (1975)"),
    ("chapters/chapter27/backmatter.tex", r"D\textbf{13}, 819 (1975)", r"D\textbf{13}, 819 (1976)"),
    ("chapters/chapter27/backmatter.tex", r"\textbf{123B}, 328 (1983)", r"\textbf{123B}, 323 (1983)"),
    ("chapters/chapter28/backmatter.tex", r"\textit{Phys. Rev. Lett.} B\textbf{436}", r"\textit{Phys. Lett.} B\textbf{436}, 257"),
    ("chapters/chapter28/backmatter.tex", r"D\textbf{27}, 1731 (1983)", r"D\textbf{27}, 2732 (1983)"),
    ("chapters/chapter28/backmatter.tex", r"\textbf{48}, 1303 (1983)", r"\textbf{48}, 1303 (1982)"),
    ("chapters/chapter28/backmatter.tex", "(1980); A.~Manohar", "(1986); A.~Manohar"),
    ("chapters/chapter28/backmatter.tex", r"H.~Georgi, \textit{Nucl. Phys.} B\textbf{238}", r"H.~Georgi, \textit{Nucl. Phys.} B\textbf{234}"),
    ("chapters/chapter28/backmatter.tex", r"B\textbf{192}, 353 (1982)", r"B\textbf{192}, 353 (1981)"),
    ("chapters/chapter28/backmatter.tex", r"\textbf{389B}, 37 (1997)", r"\textbf{389B}, 37 (1996)"),
    ("chapters/chapter28/backmatter.tex", "2385 (1985)", "2348 (1985)"),
    ("chapters/chapter28/backmatter.tex", "H.~Furstmann", r'H.~F\"urstenau'),
    ("chapters/chapter28/backmatter.tex", "Pomerol", "A.~Pomarol"),
    ("chapters/chapter29/backmatter.tex", r"B\textbf{185}, 513 (1981)", r"B\textbf{188}, 513 (1981)"),
    ("chapters/chapter30/backmatter.tex", "Leibrandt", "G.~Leibbrandt"),
    ("chapters/chapter31/backmatter.tex", r"\textbf{94}, 1105 (1995)", r"\textbf{95}, 829 (1996)"),
    ("chapters/chapter31/backmatter.tex", "Pomerol", "A.~Pomarol"),
    ("chapters/chapter32/backmatter.tex", "535 (1972)", "535 (1973)"),
    ("backmatter/indexes.tex", r"\aidxentry{Halperin, A.}", r"\aidxentry{Galperin, A.}{\aidxbib{177}, \aidxbib{306}}"),
    ("backmatter/indexes.tex", r"\aidxentry{Leibrandt, G.}", r"\aidxentry{Leibbrandt, G.}"),
    ("backmatter/indexes.tex", r"\aidxentry{Pomerol, A.}", r"\aidxentry{Pomarol, A.}"),
    ("backmatter/indexes.tex", r"\aidxentry{Furstmann, H.}", r"\aidxentry{Fürstenau, H.}"),
    ("backmatter/indexes.tex", r"\aidxbib{176}, \aidxbib{379}}", r"\aidxentry{Wess, J.}{6, 7, 8, \aidxbib{23}, 59, 83, \aidxbib{112}, \aidxbib{176}, \aidxbib{177}, \aidxbib{379}}"),
)


def read(edition: Path, relative: str) -> str:
    source = (edition / "latex" / relative).read_text(encoding="utf-8")
    return "\n".join(
        line for line in source.splitlines() if not line.lstrip().startswith("%")
    )


failures: list[str] = []
for relative, bad, good in CHECKS:
    for edition in EDITIONS:
        text = read(edition, relative)
        if bad in text:
            failures.append(f"stale text in {edition.name}/{relative}: {bad}")
        if good not in text:
            failures.append(f"missing correction in {edition.name}/{relative}: {good}")

if failures:
    raise SystemExit("\n".join(failures))

print(f"Volume III errata regression checks passed ({len(CHECKS) * len(EDITIONS) * 2} assertions).")

# Volume I errata

This file records corrections applied to the modernized transcription of
Steven Weinberg's *The Quantum Theory of Fields, Volume I: Foundations*.
The same source corrections are mirrored in the exercise edition.

## 2026-08-01 audit

The audit compared the transcription with the printed source, checked all
LaTeX labels and references, searched for duplicated words and malformed
articles, and rebuilt the complete volume. Five unambiguous prose errors were
corrected; no equation change was made.

- Section 3.8: removed the duplicated word in “the the `eigenphase'.”
- Section 5.7: corrected “theories of a charged massive particles” to
  “theories of charged massive particles,” and “a electromagnetic” to “an
  electromagnetic.”
- Section 7.7: corrected “an redundant coupling” to “a redundant coupling.”
- Appendix 7.A: restored the missing verb in “constraints can be `solved'.”
- Section 12.2: corrected “a unconventional renormalization point” to “an
  unconventional renormalization point.”

## 2026-12-01 proofread against the scan

Every chapter, problem set, reference list and figure was compared page by
page with the scanned book. Transcription slips were restored to the printed
text: dropped terms and lines, flipped signs from relabelled indices, `=`
versus `\equiv`, italics, bold vectors, misplaced citations, and the
differential macro `\dd` or imaginary-unit macro `\ii` standing in for an
index or the letter d. Those are not listed one by one.

The entries below change what Weinberg printed. Each one is forced by the
surrounding equations. The second table lists corrections that earlier passes
made silently and that are recorded here for the first time.

### Corrected in this pass

| Location | Correction and basis |
|---|---|
| Preface | “one-loop calculations of quantum chromodynamics” → “quantum electrodynamics”; Chapter 11 is QED. |
| Chapter 1, Ref. 16 | “*Wave Mechanics*, Ref. 41” → “Ref. 1”; that volume is cited in Ref. 1, and Ref. 41 is Heisenberg–Pauli. |
| 2.C | In the proof, “rows and columns for which `e^{i\phi_n}\neq0`” → `\neq1`, the condition that defines the block in (2.C.5). |
| (2.C.12) | `(CPT)^2\Psi_{p,\sigma,n}=(-1)^{2j}\Psi_{p,-\sigma,n}` → `\Psi_{p,\sigma,n}`; applying (2.C.11) twice flips σ back. |
| 3.2 | In the unnumbered equation after (3.2.9), the denominators `E_\beta-E_\alpha\pm i\epsilon`, `E_\alpha-E_\beta\pm i\epsilon` → `E_\beta-E_\gamma`, `E_\alpha-E_\gamma`; the unitary matrix in the next sentence has `E_\alpha-E_\beta\pm i\epsilon`, the overlap given by (3.1.17). |
| 3.3 | In the unnumbered PT relation, `-e^{i(\delta_\alpha+\delta_\beta)}` → `-e^{2i(\delta_\alpha+\delta_\beta)}`, the form of (3.3.54). |
| 3.8 | Before (3.8.19), “the total cross-section (3.8.14)” → (3.8.16). |
| (4.4.2) | `-p_1-\cdots-p_N` → `-p_M`; there are M unprimed momenta. |
| 4.4 | After (4.4.5), “the definition (4.2.2) of the connected matrix elements” → (4.3.2); “coefficient fractions” → “coefficient functions.” |
| 5.5 | Before (5.5.26), `\beta=-i\gamma^0` → `i\gamma^0` as defined in (5.4.13), and the middle member of (5.5.26) `-iL_\mu{}^0\gamma^\mu` → `+i`, which yields the printed result. After (5.5.42), “the field (5.5.33)” → (5.5.34). |
| 5.7 | After (5.7.18), “the brackets in (5.7.17)” → (5.7.18). In (5.7.19), `(2\pi)^{-3/2}` → `(2\pi)^{-3}`, one factor from each field. In (5.7.31), `a^{c\dagger}(\mathbf p,-\sigma)` → `a^{c\dagger}(\mathbf p,\sigma)`, which is (5.7.1) with the κ and λ just fixed. |
| (6.2.26) | `e^{iq\cdot x}` → `e^{iq\cdot(x-y)}`, as (6.2.18) and the `\delta^4(x-y)` term require. |
| 6.3 | In the fermion–boson example, the fermion denominators `+m^2` → `+M^2`. In (6.3.6), the stars on `u_m(p_2)` and `u_\ell(p_1)` are removed; initial particles carry u. |
| (6.4.12), (6.4.13) | `\delta S` → `\delta^rS`, the r-th derivative of (6.4.7). |
| (7.2.25) | Added the missing `+\frac12m^2\phi^2` to `H_0`; (7.2.22) has it and (7.2.27) needs it. |
| 7.2 footnote | “do not necessary apply” → “necessarily.” |
| 8.3 | “we do not have to do use” → “have to use.” |
| 8.6 | “sum the rate over any two orthonormal initial spin states” → “final”; the clause is about an unmeasured final spin. |
| Chapter 8 refs. | Schwinger, *Phys. Rev.* **78**, 1439 → **74**, 1439 (1948); Feynman, *Phys. Rev.* **101**, 769 → **76**, 769 (1949). |
| 9.1 | “differing is the order” → “differing in.” |
| 9.3 | “The factor `(\mathrm{Det}[4i\pi\mathcal A])^{-1/2}` in Eq. (9.3.10)” → `2i\pi`, the factor (9.3.10) shows. |
| (10.2.12)–(10.2.14) | `M_{0|-q,\sigma}(q_2\cdots q_n)` → `M_{0|q,\sigma}(q_2\cdots q_r)`; `A_n(y_r)` → `A_r(y_r)`; `e^{+iq_{r+2}\cdot y_{r+2}}` → `e^{-i\cdots}` and the bra `\Psi_{p,\sigma}` → `\langle q,\sigma|`, all as (10.2.3), (10.2.9) and (10.2.11) require. |
| 10.2 | In the Yukawa Fourier transform, the second `\delta^3(x_1-x_1')` → `\delta^3(x_2-x_2')`, and `m^2` → `m_\pi^2`. |
| (10.3.19) | `Z\delta m^2=-\Pi^*_{\mathrm{LOOP}}(0)` → `(-m^2)`, from (10.3.16) and (10.3.17). |
| 10.5 | In the Lagrangian before (10.5.20), `[\partial_\mu-iZ_3q_\ell A_\mu]` → `[\partial_\mu-iq_\ell A_\mu]`, since `q_{\mathrm B\ell}A_{\mathrm B}=q_\ell A` by (10.4.17) and (10.4.18). |
| 10.8 | Before (10.8.26), “f/P to vanish as `\omega\to0`” → `\omega\to\infty`. |
| 11.3, 11.4 | “would than be” → “then”; `i(2\pi)^2[\Sigma^*]` → `i(2\pi)^4`, matching (11.4.1). |
| (11.A.3) | `\Gamma((4-d)/2)\to2/(d-4)+\gamma` → `-2/(d-4)-\gamma`, from `\Gamma(z)\approx1/z-\gamma`. |
| 12.2 | “renders the whole integration and all its subintegrations superficially divergent” → “convergent.” |
| 13.5 | Before (13.5.13), “using Eq. (13.3.12)” → (13.5.12). |
| Chapter 13 refs. | Bloch–Nordsieck **37**, 54 → **52**, 54 (1937); Yennie–Frautschi–Suura *Ann. Phys.* **13**, 379 (1955) → (1961); Sterman–Weinberg *Phys. Rev. Lett.* **39**, 1416 → 1436. |
| (14.1.39) | `\int d^3p` → `\int d^3x` in the transform of `f_N`. |
| (14.2.23) | Restored the missing `\delta^4(p'-p)` required by (14.2.19) and (14.2.24). |
| (14.3.35) footnote | `-e^2/2(2\pi)^3` → `-e^2/(2\pi)^3` and `3\mu^2/4\pi m_e` → `3\alpha\mu^2/4\pi m_e`. |
| (14.3.48), (14.3.50) | `A^0=Ze/|\mathbf x|` → `Ze/4\pi|\mathbf x|` in rationalized units; `-Ze` → `-Ze^2/4\pi`, which gives `\alpha(Z\alpha)^4m/2\pi n^3` in (14.3.56). |

### Corrected earlier without a record

| Location | Correction |
|---|---|
| 1 refs. | Ref. 70a year 1034 → 1934; Ref. 79a “Natwink.” → “Natuurk.” |
| 2.2, 2.6, 2.7, 2.B | `U(T_2,T_1)` → `U(T_2T_1)`; P on the M=0 state acts on the ket; `|\mathbf p|/k` → `/\kappa`; derivative index in `\phi_b`; `U_{\mathcal P}U^{-1}` → 1; (2.7.34) `\eta^{\nu\rho}` → `\eta^{\mu\rho}`. |
| 3.2–3.8 | Sign of `i\epsilon` before (3.2.9); (3.3.1) `W(\Lambda,p_1)`; missing V in the 3.3 Lippmann–Schwinger equation; `d\Omega=\sin\theta\,d\theta\,d\phi`; (3.5.5) `\exp(iH_0t)`; rate `M_Z/\hbar`; Ref. 6 year 1936. |
| 4.4, 4 refs. | “will than” → “then”; “an numerical” → “a numerical”; Bakamjian; *Eksper.* |
| 5.1–5.9 | Indices between (5.1.12) and (5.1.13) and in (5.1.10); reference (5.2.8) → (5.2.10); `J_k` → `J_i` in `\mathcal J_{i0}`; (5.7.47) `u^{BA*}`; spin label on p. 241; (5.9.33) `(2p^0)^{-1/2}`; (5.9.38) `e^{ip\cdot(x-y)}`. |
| 6.1, 6.2, 6.3 | (6.1.30) energy factors; the `\Delta_F` denominator; (6.2.21) argument `(x,y)`; the missing `+M` in a fermion numerator. |
| 7.2–7.A | (7.2.19) `\sum_n`; `(\nabla\cdot\mathbf V)^2` before (7.5.17); (7.6.3) `V^\mu`; (7.5.37), (7.5.40) `\gamma^0`; stray i after (7.A.20); index clean-up before (7.4.19) and (7.5.10). |
| 8.1–8.8 | (8.1.7) `\partial_\mu`; “action of A”; (8.3.3) `\delta^3`; `\chi_1`, `\chi_2` swapped; (8.3.6) and (8.4.7) indices; “as in the”; (8.4.25) factor ½; (8.7.43) `\sigma_T=e^4/6\pi m^2`; 8.A cross-reference; (8.8.14) `\mu_{D-p}`. |
| 9.1, 9.2, 9.A | Sign after (9.1.40); time variable in a 9.2 footnote; indices r, s on `\mathcal S`. |
| 10.1–10.8 | (10.1.1) operator arguments; exponents at the start of 10.3; (10.3.4) labels; “`\rho(-p^2)\geq0`”; Zimmermann. |
| 11.2–11.4 | “Z₂−1” → “Z₃−1” twice; `q^2\eta-qq` in `S_b`; `(ma)^{-2\ell-3}`; (11.3.18), (11.3.19) `e^4/96\pi^4`; (11.4.6) `p^2x(1-x)`; “In fact”; “an upper case.” |
| 12.2–12.5 | (12.2.13) `u(p,\sigma)`; `\eta^{\mu\nu}` in the counterterm after (12.2.18); Λ in (12.4.3), (12.4.4); `\partial\mathcal G` in (12.4.8); single index in (12.5.7), (12.5.8); Zimmermann; “may therefore be violated.” |
| 13.2–13.5 | Pole `v_m\cdot q`; bound `E_T`; (13.5.8) `G^\nu(p',p+q)`; `M^{ik}` after (13.5.13); index order in (13.4.2). |
| 14.1, 14.3 | (14.1.33) `n/(2j+1)`; Fig. 14.2 caption “intermediate”; “so that they.” |

## 2026-12-01 reference-list check

Every journal citation in the chapter reference lists was looked up in
Crossref. *Physical Review*, *Physical Review Letters* and *Reviews of Modern
Physics* citations were resolved directly from their DOIs. A citation was
changed only when the DOI record's authors and title match the citing text
and differ from it in volume, page or year.

| Location | Correction |
|---|---|
| Chapter 1 refs. | Marshak–Bethe *Phys. Rev.* **77**, 506 → **72**, 506 (1947); Serber *Phys. Rev.* **43**, 49 → **48**, 49 (1935); Jordan–Klein *Z. f. Phys.* **45**, 751 (1929) → (1927); Breit *Phys. Rev.* **71**, 984 → **72**, 984 (1947). |
| Chapter 5 refs. | Burgoyne *Nuovo Cimento* **8**, 807 → 607 (1958). |
| Chapter 9 refs. | Laidlaw–DeWitt *Phys. Rev.* **D3**, 1375 (1970) → (1971). |
| Chapter 10 refs. | “M. J. Vaughan” → “M. T. Vaughn,” and *Phys. Rev.* **1254**, 1258 → **124**, 1258 (1961). |
| Chapter 11 refs. | Suura–Wichmann *Phys. Rev.* **105**, 1930 (1967) → (1957). |
| Chapter 12 refs. | Weinberg *Phys. Rev.* **118**, 838 (1959) → (1960); Sakata–Umezawa–Kamefuchi *Prog. Theor. Phys.* **7**, 327 → 377 (1952). |
| Chapter 13 refs. | Weinberg *Phys. Rev.* **140**, B515 → B516 (1965). |
| 10.4 | “Greens function(s)” → “Green's function(s)” twice, the spelling used everywhere else. |

Left as printed because the intended paper cannot be identified from the
citation alone: Pauli, *Z. f. Phys.* **37**, 263 (1926) in Chapter 1 Ref. 19
(that page begins a Heisenberg–Jordan paper); Koba–Tomonaga,
*Prog. Theor. Phys.* **3/3**, 290 (1948); and the year of the Faddeev
translation in *Theor. Math. Phys.* **1**, 1. Bethe–Salpeter, *Phys. Rev.*
**82**, 309 (1951), is the APS meeting abstract, which has no DOI of its own.

## 2026-12-01 source skim

These are ordinary-word typos in the running text. They were not compared
with the scan.

| Location | Correction |
|---|---|
| 2.7 | “non-trivial two-cocyles” → “two-cocycles”; the same paragraph already says “two-cocycle” and “cocycle.” |
| 2.7 | “with tildas dropped” → “tildes,” the plural used for the same mark in Section 9.5. |

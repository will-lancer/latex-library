# Spinning Up in Deep RL: Introduction to RL

The three "Introduction to RL" pages of OpenAI's
[Spinning Up](https://spinningup.openai.com/en/latest/) documentation, by
Joshua Achiam, typed in JHEP format. The two optional proofs that Part 3 links
to are included as appendices.

Open [`pdfs/spinningup-rl-intro/spinningup-rl-intro.pdf`](../../pdfs/spinningup-rl-intro/spinningup-rl-intro.pdf).
Rebuild with `sh build.sh` from this directory. The entry point is
`latex/master.tex`, and the bundled `jheppub.sty` supplies the format. TeX Live
with TikZ, tcolorbox, listings and beramono is required. Build files go to a
temporary directory under `/private/tmp`, and the build stops on any overfull
box or broken reference.

## Source

The text comes from the reStructuredText sources at commit `038665d` of
[openai/spinningup](https://github.com/openai/spinningup), copied through the
fork at [will-lancer/spinningup](https://github.com/will-lancer/spinningup).
Copies of the five `.rst` files, the MIT license and the three images they use
are in [`originals/spinningup-rl-intro/`](../../originals/spinningup-rl-intro/).

| Section | Source file | Online page |
| --- | --- | --- |
| 1 Key Concepts in RL | `rl_intro.rst` | Part 1 |
| 2 Kinds of RL Algorithms | `rl_intro2.rst` | Part 2 |
| 3 Intro to Policy Optimization | `rl_intro3.rst` | Part 3 |
| A Proof for Don't Let the Past Distract You | `extra_pg_proof1.rst` | Extra Material |
| B Proof for Using Q-Function in Policy Gradient Formula | `extra_pg_proof2.rst` | Extra Material |

Section numbers match the part numbers, so "Part 1" in the text means
Section 1. The per-page tables of contents became the single JHEP contents.

## Edition

Admonitions are `tcolorbox` boxes in the colours the site uses: a blue title
bar (`#2E95D3`) with white text over a warm grey body (`#EEEDEE`). The
`admonition` environment takes the title, and `shouldknow` is the common "You
Should Know" box. Code blocks keep the Pygments default colours and the line
numbers the site shows, and inline code is red monospace as in the Read the
Docs theme. Links keep the site's link colour.

The two figures are redrawn in TikZ: the agent-environment loop and the
taxonomy of algorithms, whose boxes keep the draw.io fills. The two videos in
"What Can RL Do?" became a still from the first one and links to both. The
algorithm citations, which the site gives as footnotes, are the numbered list
in Section 2.2, and names in the text point to it. The site's two ordinary
footnotes are LaTeX footnotes. Links between pages became internal links.

The `\underE` expectation macro is the one in the site's `docs/conf.py`.
Sized delimiters use `\left` and `\right`, with `\middle|` for the
conditioning bar inside an expectation. [CORRECTIONS.md](CORRECTIONS.md) lists
the few changes to the text.

## Files

| Path | Contents |
| --- | --- |
| `latex/master.tex` | Preamble, colours, macros, admonition and code-block styles |
| `latex/parts/part1.tex` to `part3.tex` | The three parts |
| `latex/parts/extra.tex` | Appendices A and B |
| `latex/figures/knocked_down_standup.png` | Still from the stand-up video |
| `CORRECTIONS.md` | Changes to the source text |
| `qa/build.log` | Log of the last build (written locally, not tracked) |

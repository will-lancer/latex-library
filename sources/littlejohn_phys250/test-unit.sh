#!/bin/sh
# Compile one unit file on its own: sh test-unit.sh lectures/lec-2015-08-27.tex
# Prints the PDF path, then any overfull boxes and errors.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
unit=${1%.tex}
name=$(basename "$unit")
build=$(mktemp -d "/private/tmp/phys250-$name.XXXXXX")
cat > "$build/wrap.tex" <<TEX
\\RequirePackage{fix-cm}
\\documentclass[11pt,twoside]{article}
\\usepackage{phys250}
\\begin{document}
\\input{$unit}
\\end{document}
TEX
cd "$here/latex"
for pass in 1 2; do
  if ! TEXINPUTS="$here/latex//:" pdflatex -interaction=nonstopmode -halt-on-error \
      -output-directory="$build" "$build/wrap.tex" > "$build/log.txt" 2>&1; then
    grep -A8 '^!' "$build/wrap.log" | head -40
    echo "FAILED: $build/wrap.log"
    exit 1
  fi
done
printf 'PDF: %s\n' "$build/wrap.pdf"
grep -E -A2 'Overfull|Underfull \\hbox \(badness 10000|LaTeX Warning' "$build/wrap.log" | head -40 || true

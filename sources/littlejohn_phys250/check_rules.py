#!/usr/bin/env python3
"""Report house-rule breaks in the Physics 250 sources.

Usage: python3 -I check_rules.py [files...]   (default: every unit file)
Flags \\frac or \\dfrac in inline math, \\tfrac, fractions in sub/superscripts,
\\big-family delimiters (use \\left/\\right; a line marked
% keep-big is exempt, for a bracket that breaks across align lines), new macro definitions and upright d.
"""
import glob, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
files = sys.argv[1:] or sorted(
    glob.glob(os.path.join(here, 'latex', d, '*.tex'))
    for d in ('lectures', 'notes', 'hw'))
files = [f for group in files for f in (group if isinstance(group, list) else [group])]

count = 0
for f in files:
    lines = open(f).read().split('\n')
    for i, line in enumerate(lines, 1):
        code = re.sub(r'(?<!\\)%.*', '', line)
        hits = []
        for m in re.finditer(r'(?<![\\$])\$([^$]+)\$', code):
            if re.search(r'\\[dt]?frac', m.group(1)):
                hits.append('fraction in inline math')
        if '\\tfrac' in code:
            hits.append('\\tfrac')
        if re.search(r'[_^]\{[^{}]*\\[dt]?frac', code):
            hits.append('fraction in a script')
        if re.search(r'\\[Bb]ig+[lr]?(?![a-zA-Z])', code) and 'keep-big' not in line:
            hits.append('\\big-family delimiter')
        if re.search(r'\\(newcommand|renewcommand|def\\|DeclareMathOperator)', code):
            hits.append('macro definition')
        if '\\mathrm{d}' in code:
            hits.append('upright d')
        for h in hits:
            count += 1
            print(f'{os.path.relpath(f, here)}:{i}: {h}: {code.strip()[:90]}')
print(f'{count} problem(s)')
sys.exit(1 if count else 0)

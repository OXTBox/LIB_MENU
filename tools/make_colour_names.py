#!/usr/bin/env python3
"""make_colour_names.py - writes LIB_MENU/Data/colour_names.txt for Menu.RGB (m1-01, 8 Dec 2026).

    python3 -I tools/make_colour_names.py [RGB_TXT]      (default /usr/share/X11/rgb.txt)

One line a colour: the name in lower case with no spaces, a tab, then r,g,b. The engine's colorNames
(552 in both OXT-Beyond and LiveCode 9.6.3) are the X11 names: 549 of them are in rgb.txt. The other 3
(MediumForestGreen, MediumGoldenrod, Transparent) are not, and Menu.RGB answers empty for them.
With no screen the engine cannot report a name's numbers itself, so the numbers come from X11.
"""
import os, re, sys

src = sys.argv[1] if len(sys.argv) > 1 else '/usr/share/X11/rgb.txt'
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Data', 'colour_names.txt')
seen = {}
for line in open(src, encoding='latin-1'):
    m = re.match(r'\s*(\d+)\s+(\d+)\s+(\d+)\s+(.+)', line)
    if m:
        name = m.group(4).strip().replace(' ', '').lower()
        seen.setdefault(name, '%s,%s,%s' % m.groups()[:3])
with open(out, 'w', newline='\n') as f:
    f.write('# colour name (lower case, no spaces) TAB r,g,b; made by tools/make_colour_names.py from X11 rgb.txt\n')
    for name in sorted(seen):
        f.write('%s\t%s\n' % (name, seen[name]))
print(len(seen), 'colours ->', out)

from pathlib import Path
import re

root = Path.cwd()
app = root / "src/App.tsx"
if not app.exists():
    candidates = list(root.rglob("App.tsx"))
    app = candidates[0] if candidates else app
s = app.read_text(encoding="utf-8") if app.exists() else ""
replacements = [
    ('className="p-6 sm:p-8 rounded-3xl bg-[#1F4D3A] text-[#FBF6EC] border-2 border-[#C9A227] shadow-xl text-center space-y-3 relative overflow-hidden"',
     'className="relative isolate overflow-hidden rounded-[2rem] border-2 border-[#C9A227] bg-[#1F4D3A] p-7 text-center text-[#FBF6EC] shadow-[0_24px_60px_rgba(31,77,58,.18)] sm:p-10 space-y-4"'),
    ('className="p-6 sm:p-8 rounded-3xl bg-[#121614] text-[#FBF6EC] border border-[#C9A227]/40 shadow-2xl space-y-6"',
     'className="space-y-6 rounded-[2rem] border border-[#C9A227]/40 bg-[#121614] p-5 text-[#FBF6EC] shadow-2xl sm:p-8"'),
    ("max-w-[200px] md:max-w-full", "max-w-[280px] sm:max-w-[320px] md:max-w-full"),
    ("NOUVEAUTÉS & PARUTIONS", "BIBLIOTHÈQUE BÉNOLI"),
    ("grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-4", "grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-5 lg:grid-cols-4"),
    ("rounded-2xl bg-[#121614] text-[#FBF6EC] border border-[#C9A227]/30 hover:border-[#C9A227]", "rounded-[1.35rem] bg-[#121614] text-[#FBF6EC] border border-[#C9A227]/30 hover:border-[#C9A227]"),
]
# Support both archive revisions: spacing may differ, or the catalogue may
# already have been expanded in a later source snapshot.
s, count = re.subn(r"ROMANS\.slice\(\s*1\s*,\s*5\s*\)", "ROMANS", s)
if count == 0:
    print("Catalogue non limité par le motif ciblé : aucun changement de pagination appliqué.")
for old, new in replacements:
    if old not in s:
        # Some archive revisions already include the corresponding layout refinement.
        continue
    s = s.replace(old, new, 1)
if app.exists():
    app.write_text(s, encoding="utf-8")
else:
    print("App.tsx absent de cette archive : refonte du bandeau ignorée.")

desk = root / "src/components/PublishingDesk.tsx"
d = desk.read_text(encoding="utf-8") if desk.exists() else ""
desk_replacements = [
    ('className="fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-3 sm:p-5 animate-in fade-in duration-200"',
     'className="fixed inset-0 z-50 flex items-center justify-center bg-black/85 p-0 backdrop-blur-md animate-in fade-in duration-200 sm:p-5"'),
    ('className="w-full max-w-5xl bg-[#171B18] border-2 border-[#C9A227]/50 rounded-3xl shadow-2xl overflow-hidden flex flex-col max-h-[92vh] text-[#FBF6EC]"',
     'className="flex h-[100dvh] max-h-[100dvh] w-full flex-col overflow-hidden border-y-2 border-[#C9A227]/50 bg-[#171B18] text-[#FBF6EC] shadow-2xl sm:h-auto sm:max-h-[94vh] sm:max-w-6xl sm:rounded-3xl sm:border-2"'),
    ('className="p-4 sm:p-6 bg-gradient-to-r from-[#1F4D3A] via-[#123326] to-[#171B18] border-b border-[#C9A227]/40 flex items-center justify-between"',
     'className="flex items-center justify-between gap-3 border-b border-[#C9A227]/40 bg-gradient-to-r from-[#1F4D3A] via-[#123326] to-[#171B18] p-4 sm:p-6"'),
    ('className="flex-1 p-4 sm:p-6 overflow-y-auto space-y-6 text-xs"',
     'className="min-h-0 flex-1 space-y-6 overflow-y-auto p-4 text-xs sm:p-6"'),
]
if desk.exists():
    for old, new in desk_replacements:
        if old in d:
            d = d.replace(old, new, 1)
    desk.write_text(d, encoding="utf-8")
else:
    print("PublishingDesk.tsx absent de cette archive : ajustement ignoré.")

grid = root / "src/components/BookGrid.tsx"
if grid.exists():
    g = grid.read_text(encoding="utf-8")
    g = g.replace("text-amber-100", "text-[#1F4D3A] dark:text-[#FBF6EC]", 1)
    grid.write_text(g, encoding="utf-8")
else:
    print("BookGrid.tsx absent de cette archive : ajustement ignoré.")

css = root / "src/index.css"
c = css.read_text(encoding="utf-8") if css.exists() else ""
marker = "/* AUREA EDITORIAL — responsive finishing layer */"
if marker not in c:
    c += """

/* AUREA EDITORIAL — responsive finishing layer */
@layer base {
  html { scroll-behavior: smooth; }
  body { min-width: 320px; }
  button, a, input, select, textarea { -webkit-tap-highlight-color: transparent; }
  button:focus-visible, a:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible {
    outline: 2px solid #C9A227;
    outline-offset: 3px;
  }
}
@media (max-width: 640px) {
  ::-webkit-scrollbar { width: 4px; height: 4px; }
  main { overflow-wrap: anywhere; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
  }
}
"""
if css.parent.exists():
    css.write_text(c, encoding="utf-8")
print("AUREA Editorial refresh applied.")
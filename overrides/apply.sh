#!/usr/bin/env bash
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$GITHUB_WORKSPACE"
cp -r "$HERE/src/." src/
mkdir -p src/lib
cp "$HERE/supabase.ts" src/lib/supabase.ts
npm install @supabase/supabase-js --no-audit --no-fund
mkdir -p public
cp "$HERE/public/manifest.json" "$HERE/public/app-sw.js" public/
for item in icon-192:192 icon-512:512 maskable-512:512; do
 n="$(printf '%s' "$item" | cut -d: -f1)"; s="$(printf '%s' "$item" | cut -d: -f2)"
 if [ -f "$ROOT/$n.png" ]; then
  if command -v convert >/dev/null 2>&1; then convert "$ROOT/$n.png" -resize "$s"x"$s" -background none -gravity center -extent "$s"x"$s" "public/$n.png"; else cp "$ROOT/$n.png" "public/$n.png"; fi
 fi
done
python3 - <<'PY'
p='src/App.tsx'
s=open(p,encoding='utf-8').read()
imp="import UniversFeatures from './components/UniversFeatures';"
if imp not in s:
 anchor="import { CommunitySection } from './components/CommunitySection';"
 if anchor not in s: raise SystemExit("Import CommunitySection introuvable.")
 s=s.replace(anchor,anchor+"\\n"+imp,1)
anchor="""            <CommunitySection
              onRewardXP={handleRewardXP}
            />"""
if "            <UniversFeatures />" not in s:
 if anchor not in s: raise SystemExit("Zone CommunitySection introuvable.")
 s=s.replace(anchor,anchor+"\\n            <UniversFeatures />",1)
if 'manifest.json' not in s:
 s=s.replace('</head>','<link rel="manifest" href="./manifest.json"><link rel="apple-touch-icon" href="./icon-192.png"></head>',1)
 s=s.replace('</body>',"<script>if('serviceWorker' in navigator){window.addEventListener('load',()=>navigator.serviceWorker.register('./app-sw.js').catch(()=>{}));}</script></body>",1)
open(p,'w',encoding='utf-8').write(s)
PY

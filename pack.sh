#!/bin/bash
# 미트볼5 폴더로 보낼 묶음. 5.2부터 앱 묶음 넷은 본체 안(meatball5/packs/)에 있어요 — 본체 하나만 묶어요.
# (옛 meatball5-game · -world · -talk · -direct 저장소는 5.1.1에서 멈춘 기록이에요. 고칠 땐 meatball5/packs/를 고쳐요.)
set -e
cd /home/claude/m5
OUT=/mnt/user-data/outputs/m5; rm -rf $OUT; mkdir -p $OUT/git $OUT/zip
d=meatball5
(cd $d && git bundle create -q $OUT/git/$d.bundle --all)
v=$(node -e "console.log(JSON.parse(require('fs').readFileSync('$d/manifest.json')).version)")
zip -qr $OUT/zip/$d-$v.zip $d -x "$d/node_modules/*" "$d/.git/*"
cp 설계안.md 작업기록.md MORNING.md 인수인계.md 패치노트_틀.md $OUT/ 2>/dev/null || true
ls -la $OUT/git $OUT/zip
